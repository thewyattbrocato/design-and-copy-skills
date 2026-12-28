Here is a **20.00-second choreography plan** covering all 4 actions (5 UI steps: search bar click + `'BRK-408'` type, `'Adjust Stock'` click, `14 → 22` change, `'Save'` click).

Before you animate, fix the source resolution: **zooming a raw 1080p capture to `2.25×` leaves only ~853×480 real pixels**, which turns labels soft on phones. Re-capture at **4K / 2× DPR** (or browser zoom 150–200% in a 4K viewport, or rebuild the UI screens as vector/DOM) so `2.25×` maps ≥1:1 to real pixels.

---

### Master Timeline (`0.00s – 20.00s`, 60 fps = 1,200 frames)

| Time (s) | Dur | Beat | Camera | Cursor | Typing / UI |
|---|---:|---|---|---|---|
| `0.00 – 1.80` | `1.80` | **Establish Kestrel** | Locked `1.00×` full app | Fades in (`0.80–1.00s`) idle in open whitespace (lower-right) | Full inventory table visible, calm state |
| `1.80 – 3.40` | `1.60` | Move to search bar | Push `1.00× → 1.90×` (`1.80–2.85s`), locks at `2.85s` | Curved Bézier arc (`1.95–3.10s`); swaps arrow → I-beam; hovers `3.10–3.40s` | Search input hover border active |
| `3.40 – 3.80` | `0.40` | **Click SKU search bar** | Locked `1.90×` | Down `80ms`, hold `70ms`, up `130ms` + soft ripple; settles `120ms` | Focus ring + blinking caret appear |
| `3.80 – 4.05` | `0.25` | Typing prep | Locked `1.90×` | Nudges ~35px down-right, dims to `45%` opacity | Caret holds steady before first char |
| `4.05 – 5.20` | `1.15` | **Type `'BRK-408'`** | Locked `1.90×` | Parked dim outside text path | 7 chars, zero typos (`1.03s` span + `0.12s` settle) |
| `5.20 – 5.65` | `0.45` | Live filter settle | Locked `1.90×` | Remains parked | Non-matching rows fade/collapse; `BRK-408` glides to row 1 |
| `5.65 – 7.05` | `1.40` | **Hold: read result** | Locked `1.90×` | Restores to `100%` near end (`6.85–7.05s`) | Shows `BRK-408` + current stock **`14`** |
| `7.05 – 8.70` | `1.65` | Pan to `'Adjust Stock'` | Pan right (`7.05–8.05s`, `1.90× → 2.00×`), locks at `8.05s` | Wide curved arc across row (`7.25–8.40s`); pointer hand; hovers `8.40–8.70s` | Button hover state active; `14` stays visible on left |
| `8.70 – 9.05` | `0.35` | **Click `'Adjust Stock'`** | Locked `2.00×` | Down `80ms`, hold `70ms`, up `130ms` + `70ms` feedback | Button presses (`scale 0.97`); modal trigger fires |
| `9.05 – 10.15` | `1.10` | Modal open & reframe | Reframe `2.00× → 2.25×` (`9.15–9.90s`), locks at `9.90s` | Still, outside qty input | Drawer/modal enters (`9.05–9.38s`) |
| `10.15 – 11.20` | `1.05` | **Hold: orient to modal** | Locked `2.25×` | Still | `BRK-408`, qty **`14`**, and `'Save'` framed together |
| `11.20 – 12.15` | `0.95` | Move to quantity field | Locked `2.25×` | Short curved arc (`11.20–11.85s`); I-beam; hovers `11.85–12.15s` | Field hover border active |
| `12.15 – 12.80` | `0.65` | **Double-click `14`** | Locked `2.25×` | Double-click (`12.15–12.43s`: 70/60/70/80ms) | Blue selection box snaps around `14`; holds `0.37s` |
| `12.80 – 13.30` | `0.50` | **Replace with `'22'`** | Locked `2.25×` | Nudges aside, dims to `45%` | `'2'` overwrites `14`, `'2'` follows (`+180ms`); delta cue (`+8`) resolves if available |
| `13.30 – 14.60` | `1.30` | **Hold: verify `'22'`** | Locked `2.25×` | Parked dim | Viewer confirms **`22`** before saving |
| `14.60 – 15.65` | `1.05` | Move to `'Save'` | Locked `2.25×` | Short curved arc (`14.60–15.35s`); pointer hand; hovers `15.35–15.65s` | `'Save'` hover state active |
| `15.65 – 16.05` | `0.40` | **Click `'Save'`** | Locked `2.25×` | Down `80ms`, hold `70ms`, up `130ms` + `120ms` feedback | Active press + brief processing/confirm state |
| `16.05 – 16.80` | `0.75` | Confirm transition | Pull back `2.25× → 1.70×` (`16.10–16.75s`), locks at `16.75s` | Drifts off text, fades `100% → 0%` (`16.20–16.60s`) | Modal closes (`16.05–16.30s`); row updates to **`22`** with soft green tint (`16.30s+`); toast slides in (`16.45–16.75s`) |
| `16.80 – 20.00` | `3.20` | **Final payoff hold** | Locked `1.70×` | Hidden | Toast (`"Stock updated"`) and `BRK-408` **`22`** both huge and legible; green tint settles neutral by `~17.60s` |

---

### 1. Cursor Choreography
- **Path geometry:** Replace straight linear lines with **cubic Bézier arcs** bowed perpendicular to travel by **8–14%** of segment distance (gentle S-curve or wrist-pivot arc). Bow the `7.25–8.40s` cross-row sweep slightly below/above the stock column so it never hides `14` while moving.
- **Velocity curve:** Use Fitts's-law easing (`cubic-bezier(0.22, 1, 0.36, 1)`)—quick launch, long deceleration tail over the last 20–25% of travel. Scale travel duration to distance (`0.65–0.75s` inside the modal; `1.05–1.15s` across the app).
- **Hover dwell (anticipation):** Stop **250–350ms** on every target before pressing down, triggering real `:hover` styles and cursor shape swaps (`arrow` → `I-beam` on inputs, `pointer` on buttons).
- **Click anatomy:** Never fire a 0-frame click. Animate cursor scale `1.0 → 0.88` over `80ms`, hold `70ms` (with target `scale(0.97)` press), release back to `1.0` over `130ms`. Pair with a subtle, low-opacity expanding ring (`320ms`, ~25% peak opacity)—not a loud starburst.
- **Phone visibility & parking:** Render the cursor at **1.5×–1.8× native OS size** (crisp SVG with thin white halo + soft shadow) so it reads on a 390px screen. Park it slightly clear at `45%` opacity while typing so it never blocks a letter, and fade it out completely after clicking `'Save'`.

### 2. Camera Zoom & Framing
- **Lock during interactions:** Move the camera *between* interactions, never *during* clicks or typing. Every press and keystroke happens on a rock-steady frame.
- **Zoom stops:**
  - `1.00×` (`0.00–1.80s`): Context only—establish Kestrel branding and table structure.
  - `1.90×` (`2.85–7.05s`): Search bar + top row framing; keep SKU and quantity readable.
  - `2.00×` (`8.05–9.05s`): Slight tighten during horizontal pan right so `14` stays on the left edge while `'Adjust Stock'` sits cleanly inside a **≥10% safe margin** on the right.
  - `2.25×` (`9.90–16.05s`): Tight modal hero crop (~70–80% frame width)—labels become unmistakably legible even inside a 16:9 mobile embed.
  - `1.70×` (`16.75–20.00s`): **Do not zoom back to `1.00×` at the end.** Stopping at `1.70×` frames *both* the confirmation toast and the updated `BRK-408 → 22` row at phone-readable size.
- **Aspect ratio note:** If this clip runs in vertical/social phone feeds (not just an inline desktop player), export a **4:5 or 1:1 reframed version** from the same 4K/vector timeline so the zoomed regions occupy ~2× more vertical screen height.
- **Motion blur:** Keep camera blur off (or minimal only on `1.80–2.85s` and `9.15–9.90s`) so table labels never smear while settling.

### 3. Typing Choreography
- **Cut the typo and 6-second drag:** Zero backspaces. Use human chunk cadence—never robotic uniform intervals—taking **`1.03s` for `'BRK-408'`** (~6× faster than raw, yet slow enough to read character-by-character on a phone):

| Char | Time (s) | Gap from prev | Why |
|---|---:|---:|---|
| `B` | `4.05` | — | Start after caret settle |
| `R` | `4.19` | `140ms` | Familiar letter run |
| `K` | `4.32` | `130ms` | Familiar letter run |
| `-` | `4.55` | `230ms` | Natural reach / chunk break before hyphen |
| `4` | `4.77` | `220ms` | Chunk break into digits |
| `0` | `4.92` | `150ms` | Steady numeric entry |
| `8` | `5.08` | `160ms` | Slight landing beat (`+120ms` before filter starts at `5.20s`) |

- **Quantity `14 → 22`:** Avoid clicking a `+` stepper 8 times (slow and visually noisy). Use **double-click select-all** so viewers see `14` highlighted in blue (`12.43–12.80s`), then overwrite cleanly:
  - `'2'` at `12.80s` (replaces highlighted `14` immediately)
  - `'2'` at `12.98s` (`+180ms` double-tap cadence)
  - If Kestrel shows a delta/preview (e.g., `+8`), fade it in from `13.00–13.30s`—instant proof of the change on small screens.
- **Caret:** Pause caret blinking during active keystrokes; resume blinking during holds.

### 4. Holds & Breathing Room
Every state change gets a dedicated read before the next action steals focus:

- **Opening establish (`1.80s`):** Long enough to recognize a warehouse inventory tool without feeling slow.
- **Filtered row (`1.40s`):** Connects the query `'BRK-408'` to its starting count `14`.
- **Modal orient (`1.05s`):** Lets eyes register the new UI layer before motion starts.
- **Pre-save verify (`1.30s`):** Makes the `14 → 22` delta unmistakable before clicking `'Save'`.
- **Final payoff (`3.20s` fully settled; `3.55s` from toast onset):** Over **10× longer** than your current `0.3s` cutoff. Lock the frame and fade the cursor out so viewers absorb `"Stock updated"` and the persisted `22`. If auto-looping, optionally apply a `0.25s` crossfade only *after* `19.75s` (or let it hard-cut cleanly on a held frame).

---

### Quick Build & QA Specs
- **Camera easing:** `cubic-bezier(0.22, 1, 0.36, 1)` for pushes/reframes; `cubic-bezier(0.4, 0, 0.2, 1)` for horizontal pan (`7.05–8.05s`).
- **Frame rate:** Author at **60 fps** (silky cursor arcs and zooms); keep 60 fps for product embeds or export 30 fps if platform-capped.
- **Phone check:** Preview the exported MP4 scaled to **~375px wide** at arm's length—if you cannot read `BRK-408`, `14`, `22`, `Adjust Stock`, `Save`, and the toast without pinching, bump the zoom stop by `+0.2×` or crop tighter to 4:5.
