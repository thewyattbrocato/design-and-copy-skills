## Executive Summary (Stakeholder Response to Marketing)

Marketing's underlying goal makes sense: the Oakridge Cleanroom airlock should feel calm, professional, and reassuring rather than harsh. We achieve that tone through clean layout, generous hold times, steady pacing, and ending Step 4 on a clear green entry cue—**without** adding unapproved claims or removing the safety interlock rule.

**Pacing math first:** Each card has **9.0 s** under a **14.0 CPS** ceiling (**126 chars max**; **117–121 chars** with 0.5–1.0 CPS headroom). The approved facts fit comfortably on their own (**5.22–8.44 CPS** instructional text; **8.78–12.11 CPS** even if facility chrome, step badges, and line breaks are all counted).

**Requested changes rejected (excluded from all 4 cards):**
- **`"Purest air on Earth!"`** — Unapproved, unverified superlative outside the approved facts; competes for glance attention on a safety-entry loop.
- **`"99.99% particle-free guaranteed"`** — Unapproved numeric/guarantee claim; introduces factual and compliance risk without substantiation in the approved facts.
- **Deleting the amber-strobe rule** — Safety-critical omission. Never remove a negation (`DO NOT`), hazard trigger (`if amber strobe flashes`), or reason (`airlock pressure stabilizing`) to make copy sound "positive."

**Illustrative example (Card 3, 9.0 s):**
- Approved safety card (instructional text only): **76 chars** → **8.44 CPS** (incl. newlines: 78 chars, **8.67 CPS**); with `OAKRIDGE CLEANROOM` + `STEP 3 OF 4` chrome: **105 chars** → **11.67 CPS** (**12.11 CPS** incl. newlines).
- Adding both requested slogans (`20 + 31 = 51 chars`, `+53` with 2 newlines) pushes instructional text alone to **127 chars → 14.11 CPS**—over the 14.0 CPS cap even before counting chrome or newlines—and **162 chars → 18.00 CPS** with chrome and newlines. Dropping the strobe rule to make room would erase the pressure-stabilization hazard warning altogether.

*(Alternative for Marketing: place verified brand messaging on approved lobby or web collateral outside the airlock procedure loop, after QA/legal approval.)*

---

## Mode & Assumptions

- **Format:** Silent, audio-free **burned-in graphic signage cards** (1 self-contained fact per card, not 2-line speech-style subtitles). Zero audio track and zero SDH tags (no `[silence]`, `[beep]`, or speaker IDs).
- **Assumed display (recalibrate if hardware differs):** 55-inch 16:9 wall monitor (`1920×1080`, `H ≈ 27.0 in`) viewed from **~12 ft** (`144 in`) under overhead cleanroom lighting, 30 fps export.

---

## The 4 On-Screen Signage Cards (36.0 s Loop)

Every card uses:
- Persistent quiet header: `OAKRIDGE CLEANROOM` (18 chars)
- Step indicator badge: `STEP X OF 4` (11 chars) + static 4-segment progress bar at bottom (`■ □ □ □` → `■ ■ ■ ■`)
- No headline repeated verbatim in the body line; all approved terms, modifiers, negations, conditions, and reasons preserved intact.

```text
┌──────────────────────────────────────────────────────────────────────┐
│  OAKRIDGE CLEANROOM                                    STEP 1 OF 4   │
│                                                                      │
│  [shoe-cover icon]                                                   │
│  Put on sterile shoe covers                                          │
│  Before stepping onto the blue tack mat.                             │
│                                                                      │
│  ━━━━━━━━━  ─────────  ─────────  ─────────                          │
└──────────────────────────────────────────────────────────────────────┘
  00:00.000 --> 00:09.000 (9.0 s)  ·  Accent: Neutral slate/blue (#38BDF8)

┌──────────────────────────────────────────────────────────────────────┐
│  OAKRIDGE CLEANROOM                                    STEP 2 OF 4   │
│                                                                      │
│  [suit/glove icon]                                                   │
│  Don bunny suit and nitrile gloves                                   │
│  Inside gowning bench zone.                                          │
│                                                                      │
│  ━━━━━━━━━  ━━━━━━━━━  ─────────  ─────────                          │
└──────────────────────────────────────────────────────────────────────┘
  00:09.000 --> 00:18.000 (9.0 s)  ·  Accent: Neutral slate/blue (#38BDF8)

┌──────────────────────────────────────────────────────────────────────┐
│  OAKRIDGE CLEANROOM                                    STEP 3 OF 4   │
│                                                                      │
│  ▌ [▲ static amber pill]  IF AMBER STROBE FLASHES:                   │
│  ▌ DO NOT open inner door.                                           │
│  ▌ Airlock pressure stabilizing.                                     │
│                                                                      │
│  ━━━━━━━━━  ━━━━━━━━━  ━━━━━━━━━  ─────────                          │
└──────────────────────────────────────────────────────────────────────┘
  00:18.000 --> 00:27.000 (9.0 s)  ·  Accent: Static matte amber (#F59E0B)

┌──────────────────────────────────────────────────────────────────────┐
│  OAKRIDGE CLEANROOM                                    STEP 4 OF 4   │
│                                                                      │
│  [● solid green circle icon]                                         │
│  Wait for solid green badge light                                    │
│  Then enter lab.                                                     │
│                                                                      │
│  ━━━━━━━━━  ━━━━━━━━━  ━━━━━━━━━  ━━━━━━━━━                          │
└──────────────────────────────────────────────────────────────────────┘
  00:27.000 --> 00:36.000 (9.0 s)  ·  Accent: Static green (#22C55E)
```

*(Note: Icons above are static vector graphics, not text characters. Card 3's amber indicator **must not flash** on screen so it stays photosensitivity-safe and cannot be confused with the real physical airlock strobe.)*

---

## Verified Timing, Character & CPS Audit

All counts verified against the **14.0 CPS** max cap (with `>= 1.0 CPS` headroom even under the strictest count—including chrome, newlines, and a trimmed **8.4 s** full-opacity hold accounting for `0.30 s` fade-in + `0.30 s` fade-out):

| Card | Timecode (36.0 s loop) | Longest Line (CPL) | Body Chars (excl. / incl. `\n`) | Body CPS @ 9.0 s | All Visible incl. Header + Step (excl. / incl. `\n`) | All-Text CPS @ 9.0 s | All-Text CPS @ 8.4 s Hold | Status |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **1** | `00:00.000 --> 00:09.000` | 39 | 65 / 66 | 7.22 / 7.33 | 94 / 97 | 10.44 / 10.78 | 11.19 / 11.55 | Pass |
| **2** | `00:09.000 --> 00:18.000` | 33 | 59 / 60 | 6.56 / 6.67 | 88 / 91 | 9.78 / 10.11 | 10.48 / 10.83 | Pass |
| **3** | `00:18.000 --> 00:27.000` | 29 | 76 / 78 | 8.44 / 8.67 | 105 / 109 | 11.67 / 12.11 | 12.50 / 12.98 | Pass |
| **4** | `00:27.000 --> 00:36.000` | 32 | 47 / 48 | 5.22 / 5.33 | 76 / 79 | 8.44 / 8.78 | 9.05 / 9.40 | Pass |

**Line-break notes (if narrower displays ever wrap text):**
- **Card 1:** Keep `the blue tack mat.` unbroken → wrap before the preposition: `Before stepping` / `onto the blue tack mat.`
- **Card 2:** Break before the conjunction → `Don bunny suit` / `and nitrile gloves`
- **Card 3:** Keep each of the 3 units on its own line (`IF AMBER STROBE FLASHES:` / `DO NOT open inner door.` / `Airlock pressure stabilizing.`).
- **Card 4:** Keep `Wait for solid green badge light` on one line so `for` and `solid green` never split from their noun phrase.

---

## Wall-Monitor Baseline Specs (1920×1080, 55" @ ~12 ft)

| Parameter | Spec |
|---|---|
| **Delivery mode** | Open burned-in MP4 signage loop (`36.0 s`, no audio track, no sidecar). Keep **one textless template master** + **one canonical card spec** so SOP updates don't require rebuilding artwork. If mirrored to an LMS/onboarding web page, provide an accessible text companion rather than un-indexed pixels alone. |
| **Reading speed / CPL** | Ceiling `14.0 CPS` (actual max `12.11 CPS` all-text incl. `\n` @ 9.0 s; `12.98 CPS` @ 8.4 s hold). Max `39 CPL` (inside 32–42 CPL signage band). |
| **Distance-scaled sizing** | Visual-angle formula (`cap ≈ 2 × D × tan(θ/2)`, `em ≈ cap / 0.70`): at 12 ft on a 55" screen (`H ≈ 27.0 in`), 15 arcmin floor ≈ `36 px`, 20–25 arcmin ≈ `48–60 px`, 28.6 arcmin (`1 in cap / 10 ft`) ≈ `69 px`. Set **headline `76 px` Bold (700–800)**, **supporting rule/reason/condition `56 px` Semibold (600)**, **step badge `38 px` Bold (700)**, **header `36 px` Semibold (600)**—never under `36 px`. |
| **Typeface** | High x-height geometric/humanist sans-serif with distinct `I`, `l`, `1`, and `0`/`O` glyphs (avoid condensed/display faces). |
| **Safe clearance** | Inner title-safe box: **10% sides** (`192 px`, usable width `1536 px`—fits Card 2's 33-char headline at `76 px` on 1 line with ~250 px spare), **8–10% top** (`86–108 px`), **10–13% bottom** (`108–140 px`) to clear bezels, mounts, and eye-level sightlines. |
| **Glare & contrast** | Solid/matte dark slate backing plate (`#0B121B`, `>= 0.90` alpha if layered) against cleanroom overhead glare. Primary text `#FFFFFF` (`> 18:1`); quiet header `#CBD5E1` (`> 12:1`). Card 3 amber pill uses `#0B121B` dark text on `#F59E0B` (`~8.9:1`); Card 4 green accent uses `#0B121B` dark text on `#22C55E` (`~7.7:1`) when filled. **Never rely on color alone**—pair amber with the warning-triangle icon + `DO NOT`, and green with the solid-circle icon + `solid green badge light`. |
| **Transitions & motion** | Calm `0.30 s` fade-in / `0.30 s` fade-out (or clean hard cut at each `9.000 s` boundary; wraps `00:36.000` → `00:00.000`). **Zero flashing (< 3 Hz), bouncing, pulsing, or ticking animations.** Note: CSS `prefers-reduced-motion` protects DOM/HTML players only, never pixels baked into an MP4, so baked-in signage stays static during each hold. |

If the installed wall monitor size or standing distance differs from **55" at 12 ft**, share those two numbers and I'll recalculate exact pixel sizes.
