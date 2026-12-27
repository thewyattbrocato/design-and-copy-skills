To avoid redesigning graphics per aspect ratio, anchor the entire system to a **single reference unit — the short edge of the frame (`S`)** — paired with **format-aware safe-box anchoring**.

Because both **16:9 HD (`1920×1080`)** and **9:16 HD (`1080×1920`)** share the exact same short edge (`S = 1080px`; `2160px` at 4K), one unified type scale and component geometry stays legible on both desktop monitors and mobile screens. Only the **anchor coordinates** and **container max-width** respond to aspect ratio (`W > H` vs. `H > W`).

---

## 1. Typography, Sizing & Line Limits

Use one clean geometric or neo-grotesque sans-serif (e.g., **Inter**, **IBM Plex Sans**, or **Geist**) with tabular numerals (`tnum`). Avoid Light/Thin weights—they shimmer under H.264/H.265 social compression.

| Component / Slot | 1080p (`S=1080`) | 4K (`S=2160`) | `% of S` | Weight & Tracking | Line Height | Line Limit | Char Limit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Title Card — Eyebrow** *(optional)* | `28px` | `56px` | `2.6%` | SemiBold, Uppercase, `+0.08em` | `1.2` | **1 line** | ≤ 28 chars |
| **Title Card — Main Title** | `72px` | `144px` | `6.7%` | Bold, `-0.02em` | `1.12` | **2 lines max** | ≤ 42 chars |
| **Title Card — Subtitle / Meta** | `36px` | `72px` | `3.3%` | Regular / Medium, `0` | `1.3` | **1 line** | ≤ 45 chars |
| **Lower-Third — Speaker Name** | `48px` | `96px` | `4.4%` | Bold, `-0.01em` | `1.15` | **1 line** | ≤ 28 chars |
| **Lower-Third — Role / Team** | `32px` | `64px` | `3.0%` | Regular / Medium, `+0.01em` | `1.25` | **1 line** | ≤ 38 chars |

**Hard editorial rules:**
- **Never wrap a speaker's name** onto two lines.
- **Never exceed 2 lines** on a Lower-Third (no 3rd line for handles/URLs; swap Role if needed).
- **Never exceed 2 lines** on a Title Card main title. At `72px`, 9:16's `820px` safe width fits ~21–22 characters per line, so a ≤ 42-character title fits cleanly in both formats without font scaling.
- **Abbreviate verbose titles** (`Staff Eng, Core Infra` instead of `Staff Software Engineer, Core Infrastructure Platform`).
- **Auto-sizing container padding:** Lower-third card uses `20px` top/bottom, `28px` right, `24px` left padding (plus a `4px` left accent bar), hugging text width dynamically (`sourceRectAtTime()` in AE / `AutoDomain` in Fusion) up to the format's max width.

---

## 2. Placement Zones & Safe Areas

### Format Safe Boxes (`1080p` coordinates)

| Format | Safe Box (`X` range) | Safe Box (`Y` range) | Max Text Width | What It Protects Against |
| :--- | :--- | :--- | :--- | :--- |
| **16:9 (`1920×1080`)** | `120px – 1800px` (`6.25%` L/R) | `96px – 960px` (`8.9%` T, `11.1%` B) | Title: `1200px` · L3: `780px` | Web player scrub bars, corner logos, TV overscan |
| **9:16 (`1080×1920`)** | `80px – 900px` (`7.4%` L, `16.7%` R) | `260px – 1300px` (`13.5%` T, `32.3%` B) | Title: `820px` · L3: `820px` | Top status/nav, right-hand Like/Share rail, bottom captions/description chrome (Shorts, Reels, TikTok, LinkedIn) |

### Component Anchoring Rules

- **Title Card (Slate Mode — full-screen intro/chapter):**
  - **16:9:** Left-aligned inside a `1200px` centered block, vertically centered (`Y center = 540px`).
  - **9:16:** Left-aligned inside the `820px` safe box, vertically centered **inside the safe box** (`Y center = 780px`, *not* geometric frame center `960px`, so it sits in the natural eye-line above bottom chrome).
- **Title Card (Overlay Mode — 9:16 cold-open hook over live speaker):**
  - Left-aligned in the **Upper Safe Band (`Y = 280px – 520px`)**, leaving the speaker's face (`Y = 540px – 1060px`) and captions (`Y = 1120px – 1300px`) clear.
- **Speaker Lower-Third:**
  - **16:9:** Anchored **Bottom-Left Safe** (`X = 120px`, bottom edge `Y = 960px`, i.e., `120px` above bottom edge).
  - **9:16 (No burnt-in captions):** Anchored **Bottom-Left Safe** (`X = 80px`, bottom edge `Y = 1300px`, i.e., `620px` above bottom edge).
  - **9:16 (Burnt-in captions active):** Docks to **Top-Left Safe** (`X = 80px`, top edge `Y = 260px`) via a single `Captions Active` template toggle so it never collides with captions or cuts across the speaker's face.

```text
16:9 WIDESCREEN (1920x1080)                9:16 VERTICAL (1080x1920)
+------------------------------------+     +----------------------+
|            top margin              |     |   TOP UI (0-260px)   |
|  +------------------------------+  |     +----------------------+
|  |                              |  |     | [L3 if Captions ON]  | 260px
|  |     [Title Card Center]      |  |     | [Hook Title Overlay] |
|  |                              |  |     |                      |
|  | [Lower-Third]   (CC center)  |  |     |    (Speaker Face     |  R
|  +------------------------------+  |     |     & Chest Zone)    |  I
|       player scrub bar (120px)     |     |                      |  G
+------------------------------------+     | [Captions / or L3]   |  H
                                           +----------------------+  T
                                           |    BOTTOM CHROME     | 1300px
                                           |   (1300-1920px /     |  U
                                           |    32% height)       |  I
                                           +----------------------+
```

---

## 3. Entrance, Hold & Exit Timing

All durations use `30fps` frame counts in parentheses (double for `60fps`).

| Phase | Title Card (16:9 Slate) | Title Card (9:16 Hook Overlay) | Speaker Lower-Third | Easing / Motion |
| :--- | :--- | :--- | :--- | :--- |
| **Trigger Delay** | `0.0s` (on cut) | `0.0s` (frame 1 hook) | `0.5s–1.0s` after speaker appears | Never trigger on a `< 4.5s` shot |
| **Entrance** | `0.40s` (`12f`) | `0.30s` (`9f`) | `0.35s` (`10–11f`) | Ease-out cubic `cubic-bezier(0.16, 1, 0.3, 1)` |
| **Hold** | `3.0s–4.0s` | `2.0s–2.5s` | `4.0s` standard (`3.5s–5.0s`) | See reading-speed formula below |
| **Exit** | `0.30s` (`9f`) | `0.25s` (`8f`) | `0.25s` (`8f`) | Ease-in `cubic-bezier(0.7, 0, 0.84, 0)` |

### Motion Choreography
- **Lower-Third Entrance:** Accent bar draws top-to-bottom (`0.22s`), backing card expands/fades in (`0.25s`), Name rises `10px` + fades `0→100%` (`+0.05s` offset), Role follows (`+0.12s` offset).
- **Title Card Entrance:** Accent rule draws left-to-right (`0.30s`), text rises `14px` + fades `0→100%` (`0.08s` stagger between Eyebrow → Title → Subtitle).
- **Exits:** Always shorter than entrances. Pure opacity fade (`100→0%`) with at most a `6px` drift—no bouncy reverse slides.

### Reading-Speed Hold Formula & Re-Appearance
- **Formula:** `Hold (s) = clamp(word_count / 2.8 + 1.5s, min, max)`
  - Lower-Third: `min = 3.5s`, `max = 5.0s` (accounts for eye travel away from speaker's face and back).
  - 16:9 Title Slate: `min = 2.5s`, `max = 4.5s`.
  - 9:16 Hook Overlay: `min = 2.0s`, `max = 3.0s` (faster pacing prevents early swipe-away).
- **Re-appearance rule:** Show a speaker's lower-third once on first appearance. Do not re-trigger in 16:9 unless they have been off-screen for `≥ 90s`; **never repeat** in a `< 60s` 9:16 short.

---

## 4. Contrast & Compression Treatment

Engineering talks cut between dark IDEs, bright white slides, and backlit conference rooms. **Never use bare text with a drop shadow**—it fails over bright slides and code. Use a self-contained backing surface guaranteed to clear **WCAG AAA (≥ 7:1)** even over pure `#FFFFFF` slides:

| Element | Spec | Purpose / Contrast Math |
| :--- | :--- | :--- |
| **Lower-Third Backing** | `#0F1218` at **86% opacity** (`rgba(15, 18, 24, 0.86)`) + `1px` border `rgba(255, 255, 255, 0.12)` + `8px` corner radius | Even over a pure `#FFFFFF` slide, blended background stays dark (`~RGB 49,51,56`), yielding **12.2:1** for primary text and **8.5:1** for secondary text. |
| **Optional Blur** | `12px` backdrop blur (if NLE renders cleanly); if not, bump backing to **90% opacity** solid. | Keeps backing crisp without slowing exports. |
| **Accent Bar** | `4px` solid left bar in brand accent (e.g., `#3B82F6` or `#22D3EE`) | Visual anchor; never use brand accent color for body/role text. |
| **Primary Text** | `#F8FAFC` (off-white, ~95% luma) | Prevents OLED/HDR halation and broadcast clipping of pure `#FFFFFF`. |
| **Secondary Text** | `#CBD5E1` (cool light gray) | Clear visual hierarchy while staying `> 8:1` over worst-case white backgrounds. |
| **Title Card (Slate)** | Solid `#0B0E14` with subtle radial vignette | Clean chapter break for 16:9 talks. |
| **Title Card (9:16 Overlay)** | Same `rgba(15, 18, 24, 0.88)` card OR top-down gradient scrim (`rgba(11,14,20,0.75)` → `0%`) | Keeps speaker visible during the first 2.5s hook while preserving `> 10:1` text contrast. |
| **Chroma Safety** | No saturated red/blue text at `< 48px`; no `1px` thin fonts | Prevents blurry edges under 4:2:0 social video compression. |

---

## 5. Simultaneous-Text Rules

To prevent visual collisions and cognitive overload, enforce a **maximum of 2 active text layers** at any moment (dense code/slides count as 1 layer).

| Layer Combination | Allowed? | Required Rule |
| :--- | :--- | :--- |
| **Title Card + Lower-Third** | **No** | Mutually exclusive. Enforce a **`≥ 0.5s` (`15f`) clear gap** after Title Card exit before Lower-Third enters. |
| **Title Card (Slate) + Captions** | **No** | Suppress burnt-in captions during full-screen title slates. |
| **Title Card (9:16 Overlay) + Captions** | **Yes** | Title Card sits in **Upper Safe Band (`Y: 280–520px`)**; Captions stay in **Lower Safe Band (`Y: 1120–1300px`)**. |
| **Lower-Third + Captions (16:9)** | **Yes** | Lower-Third is left-aligned (`max-width: 780px`); captions stay bottom-center. If using burnt-in captions, shift Lower-Third up to `bottom: 180px` (`≥ 24px` vertical clearance). |
| **Lower-Third + Captions (9:16)** | **Yes** | Toggle `Captions Active = ON` so Lower-Third docks to **Top-Left Safe (`Y: 260px`)** while captions remain in **Lower Safe Band (`Y: 1120–1300px`)**. |
| **Lower-Third + Full-Screen Slide / Code** | **No** | Hold the Lower-Third until a camera-on-speaker shot (`≥ 4.5s`). If the speaker is in a PiP box, suppress Lower-Third during dense code or trigger only on the opening camera shot. |
| **Two Non-Caption Graphics Back-to-Back** | **Rate-limited** | Minimum `0.5s` gap between exit and next entrance; max **1 non-caption graphic per 10s** in 9:16 shorts. |

---

## 6. Packaging as One Reusable Template

Build **one** template file (After Effects `.mogrt` for Premiere Pro, or a Fusion Macro for DaVinci Resolve) driven by expressions so editors never touch layout or font sizes:

1. **Auto-Responsive Aspect Detection:** Read `thisComp.width > thisComp.height` (AE) or comp aspect ratio (Resolve) to switch automatically between the 16:9 and 9:16 safe-box coordinates and `max-width` bounds, and scale linearly by `min(W, H) / 1080` for 4K timelines.
2. **Three Editor-Facing Controls Only:**
   - **Text fields** (Title/Eyebrow/Subtitle or Name/Role)
   - **`Captions Active` checkbox** (auto-docks 9:16 Lower-Third to Top-Left Safe and 9:16 Title Card to Upper-Safe)
   - **`Card Mode` dropdown** (`Slate` vs. `Overlay` for Title Cards)
3. **Built-In Guardrail:** Add a non-rendering (Guide Layer) red warning banner inside the template that triggers if `text.length > charLimit` or `lineCount > maxLines`, catching overflows before export.
