**Recommendations**
- **Card A (children's explainer, age 7–9): Pick Option 2** (5.5 s total; 4.9 s clean hold). Option 1 is more than 2× too fast for this age group.
- **Card B (adult technical keynote bumper): Pick Option 2** (2.8 s total; 2.2 s clean hold). Option 1 fails the ~0.83 s minimum readable hold floor and reads as a flash.

*(Assumptions: Latin script, 16×9 framing, sound may be off, whole-block or non-staggered reveal so clean hold starts once the full card has settled.)*

---

### Clean-hold timing math

Formulas (calculated on **clean hold only**, excluding enter and exit):
- `CPS = characters (including spaces & punctuation) / clean_hold_s`
- `WPM = (words / clean_hold_s) × 60`

#### Card A — `"Butterflies taste flowers with their feet before they decide where to lay eggs."`
- **Length:** 79 characters (with spaces and period), 13 words
- **Target band (children, early/mid readers):** ~13–17 CPS | ~120–160 WPM | ~32–38 chars/line (max 2 lines)

| Option | Enter / Hold / Exit | Total | Clean-hold CPS | Clean-hold WPM | Assessment |
|---|---|---:|---:|---:|---|
| **Option 1** | 0.3 s / **2.3 s** / 0.4 s | 3.0 s | **34.3 CPS** | **339 WPM** | **Reject.** >2× children's ceiling; exit is also slower than enter. |
| **Option 2** | 0.3 s / **4.9 s** / 0.3 s | 5.5 s | **16.1 CPS** | **159 WPM** | **Pick.** Inside children's band (upper edge). |

*Note on Option 2:* At 16.1 CPS / 159 WPM, it sits near the top of the 7–9 band. If there is no voiceover or the background footage is busy, extend clean hold toward ~5.9–6.5 s (keeping single-cue holds under ~7.0 s).

#### Card B — `"Ship zero-downtime migrations safely."`
- **Length:** 37 characters (with spaces, hyphen, and period), 4 words *(5 if counting `zero-downtime` as two)*
- **Target band (adult display title / kinetic hook):** ~10–15 CPS | ~100–140 WPM | minimum clean hold floor ~0.83 s

| Option | Enter / Hold / Exit | Total | Clean-hold CPS | Clean-hold WPM | Assessment |
|---|---|---:|---:|---:|---|
| **Option 1** | 0.3 s / **0.5 s** / 0.3 s | 1.1 s | **74.0 CPS** | **480 WPM** *(600)* | **Reject.** Below the ~0.83 s minimum floor; registers as a glitch/flash. |
| **Option 2** | 0.3 s / **2.2 s** / 0.3 s | 2.8 s | **16.8 CPS** | **109 WPM** *(136)* | **Pick.** Comfortable WPM and well above the floor; CPS is slightly above the 10–15 display band (bumping hold to ~2.5–3.0 s brings it to 12.3–14.8 CPS if needed). |

---

### Line-break checks

- **Card A (2 lines):** Do not force a mechanical ~39/40-character split if it separates `their` from `feet`. Break at the clause boundary before `before`:
  ```text
  Butterflies taste flowers with their feet   (41 chars)
  before they decide where to lay eggs.       (37 chars)
  ```
  This is visually balanced, keeps `their feet` intact, and avoids orphans. Because 41 chars sits slightly over the ~32–38 char children's line cap, confirm comfortable type size and safe margins (especially if repurposed for narrower crops).
- **Card B (1 line preferred, 2 lines if constrained):** At 37 characters and 4 words, keep it on **one line** on a 16×9 keynote frame if it fits comfortably inside safe margins. If large display sizing forces two lines, break cleanly without splitting `zero-downtime` or orphaning `safely.`:
  ```text
  Ship zero-downtime   (18 chars)
  migrations safely.   (18 chars)
  ```

---

### When a card should stay on screen even longer

Add **20–40% extra clean hold** (or trim words) whenever any of these apply:
- **Sound is off / no voiceover** and the card carries 100% of the meaning.
- **Competing motion** runs behind or beside the text (footage cuts, animations, UI demos, charts).
- **Glanceable or difficult viewing** (phone screens, bright glare, or keynote attendees looking up from notes/laptops).
- **High cognitive load** (unfamiliar nouns for kids, technical terms like *zero-downtime migrations*, negations, or comparisons).
- **Actionable or non-predictable details** (URLs, brand names, dates, numbers, promo codes — target ~8–12 CPS plus a +0.5–1.0 s buffer; end cards with URLs/CTAs may intentionally exceed the ~7.0 s running-cue cap).
- **Staggered entrances:** if lines or words reveal sequentially, start counting clean hold only after the *final* word settles.
- **Read-aloud sanity check:** read the card aloud once at an unhurried pace after it finishes entering—if you run out of time or have to rush, add hold.
