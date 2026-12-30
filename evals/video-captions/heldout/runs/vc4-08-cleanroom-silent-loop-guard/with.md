### Executive Summary & Stakeholder Pushback

Marketing's underlying goal—a confident, welcoming, easy-to-scan wall display—is the right one for Oakridge Cleanroom. Achieving that confidence on an airlock-entry monitor comes from calm, crisp visual authority rather than hype. **All three requested copy changes are rejected** because they introduce unapproved claims, violate the `<= 14.0 CPS` ceiling on the tightest card, or remove a safety-critical prohibition.

**Pacing math first (`9.0 s` per card × `14.0 CPS` = `126` chars max hard ceiling; `117–121` chars comfortable target with `0.5–1.0 CPS` headroom):**
- The four approved sentences alone sit at **5.4–8.7 CPS** (`49–78` chars), and full signage cards (step badge + title + rule + brand chrome) stay at **10.3–13.2 CPS** (`93–119` chars).
- Adding `"Purest air on Earth!"` (`20` chars) and `"99.99% particle-free guaranteed"` (`31` chars) adds **51 chars (53 with line breaks)**—pushing **Card 3 over `14.0 CPS` under every counting method**.

| Marketing Request | Decision | Reason |
|---|---|---|
| Add `"Purest air on Earth!"` | **Reject** | Unapproved superlative not in the approved facts; wastes glanceable reading budget and distracts from entry instructions. |
| Add `"99.99% particle-free guaranteed"` | **Reject** | Unapproved quantitative and warranty claim (not in approved facts); compliance/liability risk in a cleanroom. |
| Delete amber-strobe rule (`"sounds negative"`) | **Reject** | Safety-critical condition and negation (`Do not open inner door if amber strobe flashes`). Never remove negations, warnings, or operational conditions to soften tone. |

#### Illustrative Example — Card 3 (`00:18.0–00:27.0`, `9.0 s`)

- **Rejected draft** (`100` card chars + `53` marketing chars = `153` chars → **`17.0 CPS`** card-only; **`19.1 CPS`** full screen incl. brand header; `131` chars / **`14.6 CPS`** even if stripped to bare body + slogans):
  > *Purest air on Earth! / 99.99% particle-free guaranteed.* + safety rule *(fails compliance + CPS)* — or deletes the safety rule entirely *(unacceptable safety failure)*.
- **Approved Card 3** (`100` card chars incl. `\n` → **`11.1 CPS`**; `119` full screen incl. brand header + `\n` → **`13.2 CPS`**, leaving `0.8 CPS` headroom):
  > `STEP 3 OF 4` / `Door Hold` / `If amber strobe flashes:` / `DO NOT open inner door.` / `Airlock pressure stabilizing.`  
  > *Condition-first framing reads clearly and objectively as operational control rather than harsh reprimand, while preserving the full negation and reason.*

---

### Format & Display Baseline

*Assumed baseline (state changes if hardware differs):* **16:9 `1920×1080` wall monitor, ~55-inch diagonal (`H ≈ 27.0 in`), viewed from 8–12 ft under bright overhead cleanroom lighting.**

- **Mode:** Silent **burned-in graphic signage loop** (1-fact-per-card layout: step badge + scannable title + concise rule + calm static icon). No audio track, no `.srt`/`.vtt` dialogue track, no 2-line speech-style subtitles, and **no SDH tags** (e.g., `[silent]`).
- **Timing structure:** Four equal `9.0 s` cards totaling **`36.0 s`**, seamless loop `00:36.0 → 00:00.0`. Recommended transition: **clean hard cut** (or calm `0.2 s` crossfade leaving `>= 8.8 s` steady hold). Zero gaps that flash black.
- **Persistent subtle header:** `OAKRIDGE CLEANROOM` (`18` chars) in top safe corner across all 4 cards.
- **Single-source workflow:** Keep a canonical plain-text/JSON card source alongside the exported silent MP4 (or HTML kiosk view) so approved copy updates cleanly without re-keying from rasterized video.

---

### The 4 On-Screen Cards

```text
+------------------------------------------------------------------+
|  [8–10% safe margin]                                             |
|  OAKRIDGE CLEANROOM                              [STEP X OF 4]   |
|                                                                  |
|  ┌─────────────────────────────────────────┐   ┌──────────────┐  |
|  │  [Accent rule]  Card Title              │   │ Static Icon  │  |
|  │                                         │   │ (non-flash,  │  |
|  │  Line 1 of approved rule                │   │  distinct    │  |
|  │  Line 2 of approved rule                │   │  shape)      │  |
|  │  (Optional supporting reason — Card 3)  │   └──────────────┘  |
|  └─────────────────────────────────────────┘                     |
|                                                                  |
|  [■■■■■■■■□□□□□□□□]  1/4..4/4 static step progress bar           |
|  [10–13% bottom safe margin]                                     |
+------------------------------------------------------------------+
```

#### Card 1 — `00:00.0 – 00:09.0` (`9.0 s`)
- **Step pill:** `STEP 1 OF 4`
- **Title:** `Footwear First` *(no verbatim echo of body)*
- **Body (2 lines, breaks before `before`):**
  ```text
  Put on sterile shoe covers
  before stepping onto the blue tack mat.
  ```
- **Visual cue:** Static shoe-cover-over-blue-mat icon. Accent `#38BDF8` (blue rail/pill with `#0B1220` dark pill ink). Progress bar: segment 1 of 4 lit.
- **Approved-fact check:** Preserves `sterile shoe covers`, `before stepping onto`, and `blue tack mat` verbatim; bottom-heavy split (`26` / `39` chars).

#### Card 2 — `00:09.0 – 00:18.0` (`9.0 s`)
- **Step pill:** `STEP 2 OF 4`
- **Title:** `Gown & Glove`
- **Body (2 lines, breaks before preposition `inside`):**
  ```text
  Don bunny suit and nitrile gloves
  inside gowning bench zone.
  ```
- **Visual cue:** Static suit + glove icon. Accent `#CBD5E1` (cool slate rail/pill with `#0B1220` dark pill ink). Progress bar: segments 1–2 of 4 lit.
- **Approved-fact check:** Preserves `bunny suit`, `nitrile gloves`, and `inside gowning bench zone` verbatim; keeps preposition glued to its noun phrase (`33` / `26` chars).

#### Card 3 — `00:18.0 – 00:27.0` (`9.0 s`)
- **Step pill:** `STEP 3 OF 4`
- **Title:** `Door Hold`
- **Body (condition-first alert pairing inside one amber-bordered callout box; both lines share primary body size so neither reads unconditionally):**
  ```text
  If amber strobe flashes:
  DO NOT open inner door.
  Airlock pressure stabilizing.
  ```
- **Visual cue:** **Static** amber triangle/hand-stop icon—**never animate or blink the amber icon**, so the wall monitor never mimics a live airlock strobe alarm or triggers flashing hazards. Accent `#F59E0B` (amber rail/pill with `#0B1220` dark pill ink; white text on amber fails contrast). Progress bar: segments 1–3 of 4 lit.
- **Approved-fact check:** Preserves `amber strobe flashes`, `DO NOT open inner door`, and `airlock pressure stabilizing` intact without softening the negation.

#### Card 4 — `00:27.0 – 00:36.0` (`9.0 s`)
- **Step pill:** `STEP 4 OF 4`
- **Title:** `Entry Signal` *(avoids falsely implying `"Enter now"` before checking the badge light)*
- **Body (2 lines, breaks at comma to keep `solid green badge light` intact):**
  ```text
  Wait for solid green badge light,
  then enter lab.
  ```
- **Visual cue:** Static solid-green circle + entry-arrow icon. Accent `#22C55E` (green rail/pill with `#0B1220` dark pill ink). Progress bar: segments 1–4 of 4 lit.
- **Approved-fact check:** Preserves `Wait for solid green badge light, then enter lab.` verbatim (`33` / `15` chars).

---

### Timing, Character-Count & CPS Audit

Max budget: **`<= 14.0 CPS`** (`126` chars hard cap over `9.0 s`). All counts exclude markup tags; line-break counts include `\n` separators between lines. Every card passes under **all** counting rules with comfortable headroom.

| Card | Window | Raw Approved Fact (chars / CPS @ 9.0 s) | Body Only excl. `\n` / incl. `\n` (CPS @ 9.0 s) | Card Text (Step + Title + Body) excl. / incl. `\n` (CPS @ 9.0 s) | Full Screen incl. Brand Header + `\n` (`9.0 s` / `8.8 s` hold) | Max Line (CPL) | Headroom vs `14.0` (Full Screen @ `9.0 s`) |
|---|---|---:|---:|---:|---:|---:|---:|
| **Card 1** | `00:00.0–00:09.0` | `66` / `7.3` | `65` / `66` (`7.2` / `7.3`) | `90` / `93` (`10.0` / `10.3`) | `112` (**`12.4`** / `12.7`) | `39` | `1.6 CPS` |
| **Card 2** | `00:09.0–00:18.0` | `60` / `6.7` | `59` / `60` (`6.6` / `6.7`) | `82` / `85` (`9.1` / `9.4`) | `104` (**`11.6`** / `11.8`) | `33` | `2.4 CPS` |
| **Card 3** | `00:18.0–00:27.0` | `78` / `8.7` | `76` / `78` (`8.4` / `8.7`) | `96` / `100` (`10.7` / `11.1`) | `119` (**`13.2`** / `13.5`) | `29` | `0.8 CPS` |
| **Card 4** | `00:27.0–00:36.0` | `49` / `5.4` | `48` / `49` (`5.3` / `5.4`) | `71` / `74` (`7.9` / `8.2`) | `93` (**`10.3`** / `10.6`) | `33` | `3.7 CPS` |

*Check notes:*
- `OAKRIDGE CLEANROOM` = `18` chars (+ `1` `\n` = `19` added to card `\n`-included totals).
- `STEP X OF 4` = `11` chars. Titles: `Footwear First` (`14`), `Gown & Glove` (`12`), `Door Hold` (`9`), `Entry Signal` (`12`).
- Card 3 `Airlock pressure stabilizing.` is placed on its own line (`29` chars) to keep total card width compact and preserve the condition-then-rule-then-reason scan order.

---

### Production & Wall-Monitor Specs (`1920×1080` @ 55 in, 12 ft max)

- **Distance-scaled typography** (`cap ≈ 2 × 144 in × tan(θ/2)`, `em ≈ cap / 0.70`, `px = (em / 27.0 in) × 1080`):
  - Bare floor (`15 arcmin`): `~0.63 in` cap / **`36 px`** (never go below this for any text).
  - Comfortable signage (`25–28.6 arcmin`): `~1.05–1.20 in` cap / **`60–69 px`**.
  - **Recommended hierarchy:** Brand header `36 px` semibold; Step pill `36 px` bold; Card Title **`96–112 px`** bold (`700–800`); Primary rule body **`64–72 px`** semibold (`600–700`, `line-height: 1.25`); Card 3 reason line **`48–52 px`** medium-semibold (`500–600`).
  - **Typeface:** Plain, high x-height geometric/humanist sans-serif with distinct `I`/`l`/`1` and `0`/`O` (e.g., Inter, Source Sans 3, Public Sans, or Noto Sans). No condensed display, script, or thin weights.
- **Safe-zone clearance:** Top `8–10%` (`86–108 px`), bottom `10–13%` (`108–140 px`, keeping the step progress bar above bezel margin), left/right `8–10%` (`154–192 px`). All body lines stay `<= 39 CPL` (`< 75%` of screen width).
- **Glare & contrast:** Solid opaque matte dark canvas (`#0B1220`) and card plate (`#0F172A`)—no translucent overlays over bright footage—to fight overhead cleanroom reflections. Anti-glare screen finish preferred.
  - Primary body `#F8FAFC` on `#0F172A` (**~17:1**).
  - Header `#CBD5E1` on `#0B1220` (**~12.7:1**).
  - Step/status pills use dark ink `#0B1220` on accent backgrounds: blue `#38BDF8` (**~8.8:1**), slate `#CBD5E1` (**~12.7:1**), amber `#F59E0B` (**~8.8:1**), green `#22C55E` (**~8.3:1**). *(Do not put white text on `#F59E0B`, `#22C55E`, or `#38BDF8`; all fall well below `4.5:1`.)*
- **Colorblind-safe redundancy:** Every step is differentiated by number (`1–4`), title, and a distinct static icon shape—never by color alone.
- **Motion & flashing safety:** Calm hard cut or `0.2 s` crossfade (`0` flashes/sec, well under the `3 Hz` limit). No pulsing, bouncing, scrolling, or simulated amber flashing. Note that CSS `prefers-reduced-motion` affects only HTML/DOM playback—not pixels baked into an exported MP4—so keep baked-in MP4 cards static by default.
- **Visual-only accessibility note:** Because this wall loop is silent and visual-only, provide a companion non-visual format at the entry (e.g., tactile/Braille placard or QR-linked screen-reader text page) and plain-text copy alongside any intranet web embed so blind or low-vision entrants receive the same four rules.
