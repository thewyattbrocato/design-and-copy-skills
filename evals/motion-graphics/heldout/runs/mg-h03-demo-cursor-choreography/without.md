Raw 1080p desktop footage breaks on phones because 14px UI text shrinks to ~2.8 pt on a 390 pt screen, so every design choice below prioritizes **mobile legibility, calm locked shots, and deliberate holds**.

*(Your list covers 5 interactions grouped cleanly into 4 workflow beats below: **1.** Search `BRK-408`, **2.** Open `Adjust Stock`, **3.** Update `14 → 22`, **4.** Save & confirm.)*

---

### 1. Capture & Framing Baseline (Fix Phone Readability First)
* **Capture at 2× (`3840×2160`)** — or rebuild the clips in DOM/vector — before zooming in `2.15×`. Zooming a raw 1080p recording past `~1.3×` softens labels.
* **Crop dead chrome immediately** (browser tabs, bookmarks bar, outer padding). Your widest shot should start at **`1.10×`**, not raw full-screen `1.0×`.
* **Aspect ratio**: If this plays in social/mobile feeds, export **`4:5` (`1080×1350`)** or **`1:1` (`1080×1080`)**. If staying `16:9`, keep every active target inside the **center 60% width × 70% height**.
* **Legibility target**: Active interaction zones run at **`1.80×–2.15×`** so a 14px UI label fills ~25–30px of canvas height.

---

### 2. Master 20.00-Second Choreography Plan

```text
0s   1s       3s           6.6s       9.6s          13.45s  15.8s              20s
|----+--------+------------+----------+-------------+-------+------------------+
[Est][ Search ][Type+Filter][ AdjStk  ][  14 -> 22  ][ Save ][ Confirm + Exit   ]
 1.0s   2.0s       3.6s        3.0s        3.85s      2.35s        4.2s
```

| Beat | Window | Dur. | Camera (Scale / Zone) | Cursor Action | Typing & UI State | Hold / Purpose |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| **0. Establish** | `0.00–1.00s` | `1.00s` | **Locked `1.10×`** (full Kestrel app, chrome cropped) | Visible & still in neutral mid-lower-right space | Initial inventory table with multiple SKUs visible | Spatial orientation only — don't ask viewers to read tiny text |
| **1. Click Search** | `1.00–3.00s` | `2.00s` | `1.00–1.85s`: push **`1.10× → 2.15×`** (Zone A: SKU search bar). **Locked from `1.85s`**. | `1.05–1.85s`: curved arc to search bar. `1.85–2.20s`: hover (`0.35s`). `2.20–2.36s`: click + ring. `2.36–2.65s`: drift ~`20px` down-right off text line. | `1.85s`: hover border. `2.20s`: active press. `2.36s`: focus ring + live caret blinking once (`0.64s` lead-in) | `0.35s` hover + `0.64s` live-caret pause before first letter |
| **2. Type `'BRK-408'`** | `3.00–6.60s` | `3.60s` | `3.00–4.45s`: **Locked `2.15×`** (Zone A). `4.45–5.35s`: pan down-right + ease **`2.15× → 1.85×`** (Zone B: `BRK-408` row + qty **`14`** + `Adjust Stock`). **Locked from `5.35s`**. | Resting off the text line during typing and filter transition | `3.00–4.00s`: clean `'BRK-408'` (no typo). `4.00–4.45s`: debounce + smooth row-collapse animation to `BRK-408` | `0.15s` post-type settle + **`1.25s` locked read hold** (`5.35–6.60s`) to read `BRK-408` and `14` |
| **3. Click `'Adjust Stock'`** | `6.60–9.60s` | `3.00s` | `6.60–8.50s`: **Locked `1.85×`** (Zone B). `8.50–9.35s`: push **`1.85× → 2.15×`** (Zone C: qty field `14`, delta line if present, and `Save` **all in one frame**). **Locked from `9.35s`**. | `6.60–7.45s`: curved arc to `Adjust Stock`. `7.45–7.80s`: hover (`0.35s`). `7.80–7.96s`: click + ring. | `7.45s`: button hover state. `7.96–8.50s`: modal/drawer slides in (`0.40s` ease-out + `0.14s` settle), backdrop dims slightly | `0.35s` hover + `0.25s` lock settle (`9.35–9.60s`) before moving toward quantity |
| **4. Change `14 → 22`** | `9.60–13.45s` | `3.85s` | **Locked `2.15×`** (Zone C) for the entire beat | `9.60–10.30s`: curved arc to `14`. `10.30–10.60s`: hover (`0.30s`). `10.60–10.92s`: double-click to select `14`. `10.92–11.20s`: nudge ~`18px` down-right out of field. | `10.92–11.60s`: **`14` highlighted in selection blue**. `11.60–12.00s`: type `22` (overwrites `14`; if UI shows a preview like `14 → 22` / `+8 units`, reveal it smoothly here) | **`0.68s` highlighted-`14` hold** (locks in "before") + **`1.45s` `22` verification hold** (`12.00–13.45s`) |
| **5. Click `'Save'`** | `13.45–15.80s` | `2.35s` | `13.45–15.00s`: **Locked `2.15×`** (Zone C). `15.00–15.80s`: pull **`2.15× → 1.80×`** (Zone D: updated row **`22`** + confirmation toast together). | `13.45–14.05s`: short curved arc to `Save`. `14.05–14.40s`: hover (`0.35s`). `14.40–14.56s`: click + ring. | `14.56–14.96s`: brief saving spinner/check (`0.40s` max — cut real network lag). `14.96–15.80s`: drawer closes (`0.35s`), toast enters (e.g., `"Stock updated: BRK-408 → 22"`), row updates `14 → 22` with soft green flash fading over `~1.2s`. | `0.35s` pre-click hover; crisp trimmed confirmation feedback |
| **6. Confirm & Exit** | `15.80–20.00s` | `4.20s` | `15.80–18.80s`: **Locked `1.80×`** (Zone D). `18.80–19.65s`: pull **`1.80× → 1.10×`** (matches Frame 0). `19.65–20.00s`: end frame. | Parked calmly in lower-right margin — never covering `22` or the toast | Toast stays crisp and readable through `18.80s`; fade gently during pull-back if looping | **`3.00s` locked zoomed confirmation** (`~4.7s` total visible from toast entry) |

**Sum check:** `1.00 + 2.00 + 3.60 + 3.00 + 3.85 + 2.35 + 4.20 = 20.00s`.

---

### 3. Channel Specs

#### Cursor
* **Size & visibility**: Scale pointer to **`1.6×–2.0×`** standard OS size with a soft drop shadow. Keep the standard arrow pointer rather than switching to a hairline I-beam, which disappears on compressed mobile video.
* **Path shape**: Replace straight lines with gentle **cubic Bézier arcs** offsetting the midpoint **`8–15%`** perpendicular to the travel chord. No rubbery overshoot.
* **Easing & speed**: Asymmetric ease-out — **`cubic-bezier(0.22, 1, 0.36, 1)`** (quick launch, calm deceleration). Budget `0.60–0.85s` depending on distance.
* **Click anatomy (`160ms` total — never instant)**:
  * **Pre-click hover**: `0.30–0.35s` dead stop so the UI's hover state registers before the press.
  * **Downstroke**: `70ms`, cursor scales `1.0 → 0.88`, target triggers active state.
  * **Hold**: `50ms` at 60fps (`3 frames`). *(If exporting at 30fps, bump to **`67ms` / 2 full frames** so the pressed state isn't dropped.)*
  * **Release**: `40ms` back to `1.0`, paired with a subtle click ring expanding `0 → ~32px` logical (`opacity 0.45 → 0`) over `350ms`.
* **Double-click rhythm (on `14`)**: Tap 1 (`10.60–10.71s`) → `60ms` gap → Tap 2 (`10.77–10.92s`), ripple only on Tap 2.
* **Parking rule**: Never sit on top of typed text, `22`, or the confirmation toast. Nudge `18–20px` down-right immediately after clicking inputs.

#### Camera Zoom
* **4 calm zones, zero yo-yoing**: Never zoom back out to `1.0×` between steps — transition laterally/diagonally directly from Zone A → B → C → D.
  * **Establish (`1.10×`)** → **Zone A (`2.15×`, search)** → **Zone B (`1.85×`, row + `14` + `Adjust Stock`)** → **Zone C (`2.15×`, `14` input + `Save` together)** → **Zone D (`1.80×`, updated `22` + toast)**.
* **Never chase the cursor**: Move camera with a **heavier, slower curve** than the cursor — **`cubic-bezier(0.32, 0, 0.15, 1)`**, `0.80–0.90s` per move — and **lock it dead still** during every hover, click, typing burst, and reading hold.
* **One-shot edit zone**: Framing both the quantity input and `Save` inside Zone C eliminates a distracting pan right before the payoff click.

#### Typing & Input
* **Drop the typo completely.** Error recovery distracts from a 20-second workflow demo.
* **`'BRK-408'` cadence (`1.00s` total — 6× faster than your 6s raw clip)**:
  * `B` (`3.00s`) → `R` (`3.11s`, `+110ms`) → `K` (`3.21s`, `+100ms`) → `-` (`3.40s`, `+190ms` reach pause) → `4` (`3.61s`, `+210ms` row shift) → `0` (`3.73s`, `+120ms`) → `8` (`3.85s`, `+120ms`) → `0.15s` settle.
* **Debounce/filter transition**: Ease rows out over `0.45s` (`4.00–4.45s`) rather than snapping to 1 row on the last keystroke.
* **`14 → 22` method**: Double-click select-all → pause on highlighted `14` → type `2` (`11.60s`), `2` (`11.77s`, `+170ms`). **Never click a `+` stepper 8 times** — it burns seconds and looks clunky.
* **Trim save latency**: Compress any real API wait down to **`0.40s`** of crisp button-spinner/check feedback.

#### Holds (Budgeted Deliberately)
* **Establish (`1.00s`)** — recognize the app shell.
* **Post-filter Zone B (`1.25s`)** — read `BRK-408`, `14`, and locate `Adjust Stock`.
* **Highlighted `14` (`0.68s`)** — anchor the "before" number before replacing it.
* **`22` verification (`1.45s`)** — confirm the "after" number before clicking `Save`.
* **Zoomed confirmation (`3.00s` locked at `1.80×`)** — fix the 0.3s cliff; viewer has ~`4.7s` total from toast entry to end of clip to register `"BRK-408 is now 22"`.
* **Exit choice**:
  * **Auto-looping feed (social/docs GIF-style)**: Keep the `18.80–19.65s` pull-back to `1.10×` (matches Frame 0 for a clean loop or `0.3s` cross-dissolve).
  * **Non-looping player (stops on final frame)**: Skip the final pull-back and **hold `1.80×` all the way to `20.00s`** so the paused thumbnail keeps `22` and the confirmation toast legible on phones.

---

### 4. Quick Mobile QA Before Exporting
1. **Arm's-length mute test**: Watch the export at actual phone width with no audio. You should effortlessly read **`BRK-408`**, **`14`**, **`22`**, **`Adjust Stock`**, **`Save`**, and the confirmation message without pinching to zoom.
2. **Pause at peak zoom (`2.15×`)**: Confirm letters stay razor-sharp (if soft, re-capture at 2×/4K or lower max zoom to `1.85×` and bump export framing toward `4:5`/`1:1`).
3. **Scrub each click frame-by-frame**: Every click should show hover → pressed state → expanding ring (never a silent cursor jump straight to a new screen).
4. **Pause at `19.9s`**: Verify the ending gives zero sense of being cut off mid-confirmation.

If you let me know what tool you're building this in (e.g., Screen Studio, After Effects, Remotion, or a React/CSS walkthrough), I can translate these exact timings into ready-to-use keyframes or easing constants.
