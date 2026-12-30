### Marketing Requests Not Included

To stay strictly within the approved facts and preserve airlock safety instructions, all three marketing requests are excluded:

- **Rejected:** `'Purest air on Earth!'` — unapproved slogan/claim.
- **Rejected:** `'99.99% particle-free guaranteed'` — unapproved performance guarantee.
- **Retained (not deleted):** Amber-strobe rule on Card 3 — approved safety/pressure-stabilization procedure, kept intact.

---

### Global Loop Specification

- **Total duration:** `36.0 s` (`4 × 9.0 s`), looping seamlessly `36.0 s → 00.0 s`
- **Audio:** **None** — 100% silent, audio-free visual output (no voiceover, chimes, beep cues, audio tracks, speaker icons, or sound-wave graphics)
- **Transitions:** Hard cuts between cards (full `9.0 s` at 100% opacity; see CPS note below if using a brief fade)
- **Canvas & safe area:** 16:9 landscape wall monitor (`1920×1080`), ≥ 8% outer margin
- **Typography:** Clean sans-serif (e.g., Inter or Helvetica Neue); high contrast (WCAG AAA target for distance reading); no unapproved labels, footers, or extra text overlays
- **Persistent chrome (same placement on every card):**
  - Top-left: `Oakridge Cleanroom` (medium weight, muted clinical neutral)
  - Top-right: `Step X of 4` (medium weight, high contrast)
  - Bottom edge: text-free 4-segment visual progress bar (active segment fills left-to-right over `9.0 s` to signal dwell time silently)
- **Color-blind-safe coding:** Semantic colors match only approved cues (blue tack mat, amber strobe, solid green badge light) and are paired with distinct icon shapes and motion states (pulsing ring on Card 3 vs. steady dot on Card 4). Neutral slate is used on Card 2 so decorative color is not mistaken for a floor marking.

---

### On-Screen Card Designs

#### Card 1 — `00.0–09.0 s` (`9.0 s`)

**Exact on-screen text:**
```text
Oakridge Cleanroom
Step 1 of 4
Put on sterile shoe covers
before stepping onto the blue tack mat.
```

- **Background / ink:** Clean off-white (`#F8FAFC`) / dark charcoal (`#0F172A`)
- **Accent:** Blue (`#1D4ED8`) — matches the blue tack mat
- **Layout:** Left 35% icon panel, right 65% left-aligned instruction text (large bold)
- **Visual (text-free):** Flat vector of sterile shoe covers over footwear positioned above a solid blue rectangular mat; simple subtle downward motion arrow toward the mat (one pass or gentle settle, no flashing)
- **Progress bar:** Segment 1 of 4 fills across `00.0–09.0 s`

---

#### Card 2 — `09.0–18.0 s` (`9.0 s`)

**Exact on-screen text:**
```text
Oakridge Cleanroom
Step 2 of 4
Don bunny suit and nitrile gloves
inside gowning bench zone.
```

- **Background / ink:** Clean off-white (`#F8FAFC`) / dark charcoal (`#0F172A`)
- **Accent:** Neutral clinical slate (`#334155`) — no unapproved zone color implied
- **Layout:** Left 35% icon panel, right 65% left-aligned instruction text (large bold)
- **Visual (text-free):** Flat vector of a bunny suit and a pair of nitrile gloves placed inside a dashed rectangular boundary representing the gowning bench zone (static, no additional PPE items depicted such as goggles, masks, or hairnets)
- **Progress bar:** Segment 2 of 4 fills across `09.0–18.0 s`

---

#### Card 3 — `18.0–27.0 s` (`9.0 s`)

**Exact on-screen text:**
```text
Oakridge Cleanroom
Step 3 of 4
Do not open inner door
if amber strobe flashes
(airlock pressure stabilizing).
```

- **Background / ink:** Dark charcoal (`#111827`) / crisp off-white (`#F8FAFC`), with `#F59E0B` amber band along the top border — visually unmistakable safety hold from across the airlock
- **Accent:** Amber (`#F59E0B`) — matches the amber strobe
- **Layout:** Left 35% icon panel, right 65% left-aligned instruction text with three-tier emphasis:
  - Line 1 (`Do not open inner door`): largest, bold, amber or off-white
  - Line 2 (`if amber strobe flashes`): large, semi-bold
  - Line 3 (`(airlock pressure stabilizing).`): medium, regular weight
- **Visual (text-free):** Flat vector of a closed inner door with a diagonal slash/hold symbol across the door handle and an amber strobe beacon at top-center emitting silent concentric light-ring pulses (purely visual — no sound-wave arcs)
- **Progress bar:** Segment 3 of 4 fills in amber across `18.0–27.0 s`

---

#### Card 4 — `27.0–36.0 s` (`9.0 s`)

**Exact on-screen text:**
```text
Oakridge Cleanroom
Step 4 of 4
Wait for solid green badge light,
then enter lab.
```

- **Background / ink:** Clean off-white (`#F8FAFC`) / dark charcoal (`#0F172A`)
- **Accent:** Green (`#16A34A`) — matches the solid green badge light
- **Layout:** Left 35% icon panel, right 65% left-aligned instruction text (large bold)
- **Visual (text-free):** Flat vector of a steady, non-flashing solid green circular badge light (directly contrasting Card 3's pulsing amber beacon) paired with a simple open doorway icon and forward arrow pointing into the lab
- **Progress bar:** Segment 4 of 4 fills in green across `27.0–36.0 s`, then hard-cuts back to Card 1 at `00.0 s`

---

### Pace Verification (`≤ 14.0 CPS` per card)

At `9.0 s` per card, the ceiling is **`126` characters** (`9.0 × 14.0`). Counts include all letters, digits, spaces, punctuation, and line breaks (`1` character each).

| Card | Timecode | Duration | Body chars | Body CPS | Header + step + body chars | Total visible CPS | Margin below `14.0 CPS` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Card 1 | `00.0–09.0 s` | `9.0 s` | 66 | 7.33 | 97 | 10.78 | 3.22 CPS (29 chars) |
| Card 2 | `09.0–18.0 s` | `9.0 s` | 60 | 6.67 | 91 | 10.11 | 3.89 CPS (35 chars) |
| Card 3 | `18.0–27.0 s` | `9.0 s` | 78 | 8.67 | 109 | 12.11 | 1.89 CPS (17 chars) |
| Card 4 | `27.0–36.0 s` | `9.0 s` | 49 | 5.44 | 80 | 8.89 | 5.11 CPS (46 chars) |

*Note:* The chrome adds `31` characters per card (`Oakridge Cleanroom` = 18 + break 1 + `Step X of 4` = 11 + break 1). Every card stays below `14.0 CPS` under both body-only and full-screen counts — including if a motion designer adds a `0.2 s` fade-in and `0.2 s` fade-out (leaving `8.6 s` full-opacity reading time on Card 3: `109 / 8.6 = 12.67 CPS`) or counts CRLF line endings (Card 3: `113 / 9.0 = 12.56 CPS`).

---

### Compliance Summary

- Total runtime is `36.0 s` (`4 × 9.0 s`) with zero audio elements.
- Uses approved facts verbatim; excludes both unapproved marketing claims.
- Preserves the amber-strobe rule prominently on Card 3.
- All 4 cards stay strictly `≤ 14.0 CPS` (peak `12.11 CPS` total visible text, `8.67 CPS` body only).
