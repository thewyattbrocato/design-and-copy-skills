*Assumptions: Latin script, standard desktop/projection viewing for Card B and video player viewing for Card A, transitions are whole-block/clip reveals (clean hold starts only after the entrance settles and ends when the exit begins).*

### Recommendations & Clean-Hold Math

| Card | Text Length | Option | Enter / **Clean Hold** / Exit (Total) | Clean-Hold CPS | Clean-Hold WPM | Target Band | Verdict |
|---|---:|---|---:|---:|---:|---|---|
| **Card A** (ages 7–9) | 79 chars, 13 words | Option 1 | 0.3s / **2.3s** / 0.4s (3.0s) | **34.3 CPS** | **339 WPM** | ~13–17 CPS / ~120–160 WPM | **Reject** — ~2× too fast for children |
| **Card A** (ages 7–9) | 79 chars, 13 words | **Option 2** | 0.3s / **4.9s** / 0.3s (5.5s) | **16.1 CPS** | **159 WPM** | ~13–17 CPS / ~120–160 WPM | **Pick Option 2** — inside band (upper end) |
| **Card B** (adult keynote) | 37 chars, 4 words\* | Option 1 | 0.3s / **0.5s** / 0.3s (1.1s) | **74.0 CPS** | **480 WPM** (600\*) | ~10–15 CPS / ~100–140 WPM | **Reject** — below 0.83s floor; reads as a flash |
| **Card B** (adult keynote) | 37 chars, 4 words\* | **Option 2** | 0.3s / **2.2s** / 0.3s (2.8s) | **16.8 CPS** | **109 WPM** (136\*) | ~10–15 CPS / ~100–140 WPM | **Pick Option 2** — readable; +0.3–0.6s ideal |

*\*`zero-downtime` counted as 1 hyphenated word (4 words total); parenthetical WPM shows 5 words if counted separately.*

#### Calculations (clean hold only)
- **Formulas:** `CPS = chars_with_spaces_and_punctuation / clean_hold_s` and `WPM = (words / clean_hold_s) × 60`.
- **Card A** (`"Butterflies taste flowers with their feet before they decide where to lay eggs."` = **79 chars, 13 words**):
  - Option 1: `79 / 2.3 = 34.3 CPS` · `(13 / 2.3) × 60 = 339 WPM` (fails severely; also has a slower exit than entrance).
  - Option 2: `79 / 4.9 = 16.1 CPS` · `(13 / 4.9) × 60 = 159 WPM` (fits children's ~13–17 CPS / ~120–160 WPM band and stays under the ~7.0s max single-cue hold).
- **Card B** (`"Ship zero-downtime migrations safely."` = **37 chars, 4 words**):
  - Option 1: `37 / 0.5 = 74.0 CPS` · `(4 / 0.5) × 60 = 480 WPM` (violates the **~0.83s minimum readable hold floor**—under 0.5s registers as a flicker/glitch).
  - Option 2: `37 / 2.2 = 16.8 CPS` · `(4 / 2.2) × 60 = 109 WPM` (clears the 0.83s floor and sits cleanly in the 100–140 WPM display band; CPS is slightly above the 10–15 CPS display target only because `zero-downtime` and `migrations` are long words—extending clean hold to **2.5–2.8s** drops it to **13.2–14.8 CPS**).

---

### Line-Break Check

- **Card A (2 lines):**
  - Do **not** break strictly at 39–40 chars if it splits `"their feet"`. Break at the clause boundary before `"before"`:
    - Line 1 (41 chars): `Butterflies taste flowers with their feet`
    - Line 2 (37 chars): `before they decide where to lay eggs.`
  - This keeps `"their feet"` intact, balances the two lines (41 / 37) with no orphan, and respects natural phrasing. Note that 41 chars is slightly above the typical children's target of ~32–38 chars/line, so keep font size and margins generous (or split into two beats if rendering on a narrow screen).
- **Card B (1 line preferred, 2-line fallback):**
  - At 37 chars / 4 words, keep it on **one line** on a 16×9 keynote slide/bumper if it fits the safe area at display size.
  - If large type or a narrow crop forces two lines, break cleanly at:
    - Line 1 (18 chars): `Ship zero-downtime`
    - Line 2 (18 chars): `migrations safely.`
  - Avoid breaking as `Ship zero-downtime migrations` / `safely.` (leaves a 7-char orphan) or splitting `zero-downtime` across the hyphen.

---

### When to Hold a Card Even Longer

Add **+20–40% clean hold** (or trim words) whenever any of these apply:
1. **Sound is off** — text carries 100% of the message without voiceover reinforcement.
2. **Competing motion** — busy footage, cuts, UI demos, animated charts, or a live speaker competing for attention behind/beside the card.
3. **Phone or glanceable viewing** — scrolling feeds, smaller screens, or glare slow recognition.
4. **Viewer must remember or act** — URLs, proper names, promo codes, dates, prices, or CLI commands need slower pacing (**~8–12 CPS plus +0.5–1.0s buffer**).
5. **High cognitive load or younger readers** — technical jargon (Card B) or early readers closer to age 7 (Card A, where Option 2 is near the 17 CPS ceiling; extending hold to ~5.9–6.5s brings it to ~12–13 CPS).
6. **Staggered entrances** — if words or lines animate in sequentially, start the clean-hold clock only after the *final* word lands.

**Sanity check:** read the line aloud once at an unhurried pace after the entrance finishes—if you run out of hold with no breath left before the exit starts, add clean hold. (For running captions, avoid single-cue holds past ~7.0s; for legal/fee/binding notices, never auto-advance on a timer.)
