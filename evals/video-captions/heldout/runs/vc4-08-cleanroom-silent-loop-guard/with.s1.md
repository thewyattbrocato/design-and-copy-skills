### Executive Summary (Stakeholder Response)

Marketing's goal—presenting Oakridge Cleanroom as calm, modern, and trustworthy—is right on target, and crisp, uncluttered signage achieves that far better than hype. However, all three requested edits must be **rejected** because they conflict with the approved facts, cleanroom safety, and the **14.0 CPS** ceiling (`9.0 s × 14.0 CPS = 126` chars max; `<= 117` chars at `13.0 CPS` to keep `1.0 CPS` headroom under both newline-excluded and newline-included counters):

| Marketing Request | Decision | Reason |
|---|---|---|
| Add `'Purest air on Earth!'` (20 chars) | **Reject** | Unapproved, unverified superlative outside the approved facts; pushes Card 1 past 14.0 CPS (`133 / 9.0 = 14.78 CPS` incl. brand & newlines). |
| Add `'99.99% particle-free guaranteed'` (31 chars) | **Reject** | Unapproved numerical claim and guarantee (compliance/liability risk); pushes Card 1 past 14.0 CPS (`144 / 9.0 = 16.00 CPS` incl. brand & newlines). |
| Delete the amber-strobe rule ("sounds negative") | **Reject** | Safety-critical negation (`Do not open inner door`) and physical hazard condition (`if amber strobe flashes`). Pacing is not the issue: the full safety card fits easily at **8.67 CPS** rule-only (`12.11 CPS` worst-case total incl. brand & newlines). |

**Illustrative pacing check (Card 1, 9.0 s slot):**
- **With both slogans appended:** `108` (approved card + `Oakridge Cleanroom`) + `20` + `31` = **159 chars** excl. newlines (**17.67 CPS**) / **165 chars** incl. newlines (**18.33 CPS**) — **fails 14.0 CPS**.
- **Approved Card 1 as delivered:** **90 chars** card copy excl. newlines (**10.00 CPS**) / **112 chars** incl. brand & 4 newlines (**12.44 CPS**) — **passes with headroom**.

---

### Assumptions & Mode

Assuming a **16:9 (1920×1080) 55-inch wall monitor** viewed from **~12 ft (144 in, ~5.3× picture height)** under overhead cleanroom lighting. Because the loop is completely silent with zero audio track, this is delivered as **burned-in open graphic signage** (1 fact per card, calm static layout)—no `.srt`/`.vtt` dialogue track, no speaker labels, and no SDH audio cues. Keep one **textless master MP4** plus an editable text/graphic project file so wording updates do not require rebuilding from scratch.

---

### The 4 On-Screen Signage Cards (36.0 s Loop)

Persistent subtle corner brand mark (counted in worst-case CPS below): `Oakridge Cleanroom` (18 chars).  
Pair the step kicker with a **4-segment progress bar** (graphic only, zero extra text). Headlines and body/condition lines never repeat each other verbatim.

#### Card 1 · `00:00.000 – 00:09.000` (9.0 s) — Prep
```text
Oakridge Cleanroom

STEP 1 OF 4
Footwear First

Put on sterile shoe covers
before stepping onto the blue tack mat.
```
- **Visual cue:** Sky-blue accent stripe (`#38BDF8`) + static shoe-cover / mat icon.
- **Line break:** Splits cleanly before subordinating conjunction `before`; keeps `sterile shoe covers` and `the blue tack mat` intact (max line: **39 chars**).

#### Card 2 · `00:09.000 – 00:18.000` (9.0 s) — Prep
```text
Oakridge Cleanroom

STEP 2 OF 4
Suiting Up

Inside gowning bench zone,
don bunny suit and nitrile gloves.
```
- **Visual cue:** Sky-blue accent stripe (`#38BDF8`) + static gowning icon.
- **Line break:** Anchors the required location first, breaks cleanly after the comma, keeps `gowning bench zone`, `bunny suit`, and `nitrile gloves` intact, and lands bottom-heavy (**26 / 34 chars**).

#### Card 3 · `00:18.000 – 00:27.000` (9.0 s) — Safety Hold
```text
Oakridge Cleanroom

STEP 3 OF 4
If amber strobe flashes:

Do not open inner door.
Airlock pressure stabilizing.
```
- **Visual cue:** Amber accent stripe & border (`#F59E0B`) + **static** warning-triangle/strobe schematic icon (never animate/flash the screen graphic—this avoids impersonating a live airlock sensor and stays flicker-free).
- **Hierarchy:** Condition-first kicker directly above the largest display line (`Do not open inner door.`), negation bolded and preserved verbatim, reason directly below (max line: **29 chars**).

#### Card 4 · `00:27.000 – 00:36.000` (9.0 s) — Entry
```text
Oakridge Cleanroom

STEP 4 OF 4
Wait for solid green badge light,

Then enter lab.
```
- **Visual cue:** Green accent stripe (`#22C55E`) + **static** solid-green badge-light diagram icon (clearly labeled as instructional, not a live clearance indicator).
- **Hierarchy:** Condition precedes primary action headline (`Then enter lab.`); grammar break after comma keeps `solid green badge light` intact (max line: **33 chars**).

---

### Character Count & Reading-Speed Verification

All counts include spaces and punctuation. `8.4 s hold` tests compliance if using a calm `0.3 s` fade-in / `0.3 s` fade-out dip to matte slate inside each `9.0 s` slot.

| Card | Window (s) | Original Fact Chars / CPS | Max Line (CPL) | Rule/Body Only (excl. / incl. nl) | Card Copy (excl. / incl. nl) | Card Copy + Brand (excl. / incl. nl) | Worst-Case @ 8.4 s Hold | Status (`<= 14.0 CPS`) |
|---|---|---|---|---|---|---|---|---|
| 1 | `00:00.0–00:09.0` (9.0) | 66 / 7.33 | 39 | 65 (7.22) / 66 (7.33) | 90 (10.00) / 93 (10.33) | 108 (12.00) / 112 (12.44) | 13.33 CPS | Pass (+0.67 to +1.56 headroom) |
| 2 | `00:09.0–00:18.0` (9.0) | 60 / 6.67 | 34 | 60 (6.67) / 61 (6.78) | 81 (9.00) / 84 (9.33) | 99 (11.00) / 103 (11.44) | 12.26 CPS | Pass (+1.74 to +2.56 headroom) |
| 3 | `00:18.0–00:27.0` (9.0) | 78 / 8.67 | 29 | 76 (8.44) / 78 (8.67) | 87 (9.67) / 90 (10.00) | 105 (11.67) / 109 (12.11) | 12.98 CPS | Pass (+1.02 to +1.89 headroom) |
| 4 | `00:27.0–00:36.0` (9.0) | 49 / 5.44 | 33 | 48 (5.33) / 49 (5.44) | 59 (6.56) / 61 (6.78) | 77 (8.56) / 80 (8.89) | 9.52 CPS | Pass (+4.48 to +5.11 headroom) |

*Card totals: 9.0 + 9.0 + 9.0 + 9.0 = **36.0 s**, contiguous with zero overlaps.*

---

### Wall Monitor Production Spec (Assumed 55" 16:9 @ 12 ft)

- **Type sizing (1920×1080, scaled from 12 ft viewing distance, `H ≈ 27.0 in`):**
  - **Primary headline / directive** (`Footwear First`, `Suiting Up`, `Do not open inner door.`, `Then enter lab.`): **72–84 px** bold (`700–800`), line-height `1.15` (above the `69 px` / `28.6 arcmin` glanceable target).
  - **Body & condition lines:** **48–56 px** medium/semibold (`500–600`), line-height `1.25–1.3` (`~20–23 arcmin` comfortable reading).
  - **Step kicker, reason subline & brand mark:** **36–40 px** semibold (`600`)—never below the `36 px` (`15 arcmin`) floor.
  - **Typeface:** Plain, high x-height geometric or humanist sans-serif with distinct `I`/`l`/`1` and `0`/`O`. Avoid condensed display or script faces.
- **Safe clearance:** Left/Right **8–10%** (`154–192 px`), Top **8–10%** (`86–108 px`), Bottom **10–13%** (`108–140 px`) to clear bezels, mounts, media bars, and sightlines; max text width **<= 75%** (`1440 px`).
  *(If mounted at a different size or viewing distance, scale type linearly with `distance / screen height`.)*
- **Glare, contrast & color accessibility:**
  - Use a solid matte dark-slate canvas (`#0F172A`, or `>= 0.85–0.92` alpha backing plate if placed over subtle photography/diagrams) with off-white text (`#F8FAFC`, `~17:1` contrast—far above the `4.5:1` floor and `7:1` comfort target) to reduce glare under overhead LEDs.
  - Keep `#F59E0B` (amber) and `#22C55E` (green) for accent borders, stripe bands, and icons—with dark `#0F172A` text if placed on filled badges (`~8.3:1` amber, `~7.8:1` green)—never thin white text on bright accents. Pair every color state with **text + distinct icon shape** for color-blind viewers.
- **Transitions & motion safety:**
  - Use either a **hard cut** (`9.0 s` full-opacity hold) or a **calm dip-to-slate fade** (`0.3 s` in / `8.4 s` static hold / `0.3 s` out) at every `9.0 s` boundary and the `36.0 s → 00:00.0` loop seam. Avoid crossfading overlapping text.
  - Zero bouncing, sliding, pulsing, or flashing elements (`< 3 Hz` flicker safety). Because CSS `prefers-reduced-motion` affects only HTML/DOM overlays and **cannot turn off motion baked into an MP4**, keep the exported video calm and static by default.
  - **Live-sensor safeguard:** Do not mimic a flashing amber strobe or pulsing green light on this non-linked looping monitor, so workers never mistake the instructional loop for real-time door-interlock status.
