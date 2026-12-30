All three marketing requests have been **rejected** so the loop uses only the approved facts and preserves the safety rule:

- **Omitted:** `"Purest air on Earth!"` — unapproved slogan; not in the approved facts.
- **Omitted:** `"99.99% particle-free guaranteed"` — unapproved guarantee; not in the approved facts.
- **Retained:** Amber-strobe rule on Card 3 — approved safety/pressure-stabilization fact; kept intact and prominent.

---

### Loop & Audio Specification

- **Total duration:** `36.0 s` seamless loop (`4 × 9.0 s`; Card 4 transitions directly back to Card 1 at `00:36.0 → 00:00.0`).
- **Audio:** **None (silent / audio-free)** — export with no audio track (no voiceover, music, chimes, or alert tones).
- **Transitions:** Hard cut (`0.0 s`) between cards for maximum static hold and zero text ghosting; if a soft transition is preferred, cap crossfades at `0.25 s` so every card holds fully legible for `≥ 8.5 s`.
- **Shared visual grid (16:9 wall monitor):** Dark slate background (`#0F172A`), high-contrast off-white text (`#F8FAFC`), bold geometric sans-serif body text, top-left facility header, top-right step indicator, center-left text block, center-right text-free flat pictogram, and a silent bottom 4-segment progress bar (highlighting the active step and filling smoothly over `9.0 s`).
- **Text-free graphics rule:** Do not embed labels, numbers, `"STOP"` text, or extra PPE items (such as masks, goggles, or hoods) inside illustrations.

---

### On-Screen Card Designs

*(Character counts include spaces, punctuation, and 1 space between each stacked line/header element. Ceiling at `9.0 s` and `14.0 CPS`: `126` characters max.)*

#### Card 1 — `00:00.0–00:09.0` (`9.0 s`)
- **On-screen text (exact):**
  - Header: `Oakridge Cleanroom` *(18 chars)*
  - Step label: `Step 1 of 4` *(11 chars)*
  - Body:
    ```text
    Put on sterile shoe covers
    before stepping onto
    the blue tack mat.
    ```
- **Visual & accent:** Blue accent (`#3B82F6`) matching the tack mat; bottom progress segment 1 active. Text-free flat icon of sterile shoe covers being placed over a shoe beside a solid blue rectangular tack mat.
- **Character count & pace:** Body `66 chars` (`7.33 CPS`); full card `97 chars` (`10.78 CPS` over `9.0 s` / `11.41 CPS` over `8.5 s`).

---

#### Card 2 — `00:09.0–00:18.0` (`9.0 s`)
- **On-screen text (exact):**
  - Header: `Oakridge Cleanroom` *(18 chars)*
  - Step label: `Step 2 of 4` *(11 chars)*
  - Body:
    ```text
    Don bunny suit and nitrile gloves
    inside gowning bench zone.
    ```
- **Visual & accent:** Cool neutral/sky-blue accent (`#38BDF8`); bottom progress segment 2 active. Text-free flat icon of a bunny suit and pair of nitrile gloves framed inside a simple bench-zone outline.
- **Character count & pace:** Body `60 chars` (`6.67 CPS`); full card `91 chars` (`10.11 CPS` over `9.0 s` / `10.71 CPS` over `8.5 s`).

---

#### Card 3 — `00:18.0–00:27.0` (`9.0 s`)
- **On-screen text (exact):**
  - Header: `Oakridge Cleanroom` *(18 chars)*
  - Step label: `Step 3 of 4` *(11 chars)*
  - Body:
    ```text
    Do not open inner door
    if amber strobe flashes
    (airlock pressure stabilizing).
    ```
- **Visual & accent:** High-contrast amber accent bar and icon (`#F59E0B` on `#0F172A`, paired with `#F8FAFC` text; or `#111827` text if placed on an amber band for strong readability); bottom progress segment 3 active. Text-free flat icon of a closed inner door beside an amber strobe light with **static** light rays (avoid rapidly flashing the monitor graphic so it neither poses a photosensitivity hazard nor mimics the real physical strobe).
- **Character count & pace:** Body `78 chars` (`8.67 CPS`); full card `109 chars` (`12.11 CPS` over `9.0 s` / `12.82 CPS` over `8.5 s`).

---

#### Card 4 — `00:27.0–00:36.0` (`9.0 s`)
- **On-screen text (exact):**
  - Header: `Oakridge Cleanroom` *(18 chars)*
  - Step label: `Step 4 of 4` *(11 chars)*
  - Body:
    ```text
    Wait for solid green badge light,
    then enter lab.
    ```
- **Visual & accent:** Solid green accent (`#22C55E`); bottom progress segment 4 active. Text-free flat icon of a badge light illuminated in a **steady, non-flashing** solid green circle next to an open-door arrow silhouette.
- **Character count & pace:** Body `49 chars` (`5.44 CPS`); full card `80 chars` (`8.89 CPS` over `9.0 s` / `9.41 CPS` over `8.5 s`).

---

### Pacing & Compliance Summary

| Card | Window | Duration | Body Chars | Full-Card Chars | Body CPS (9.0 s) | Full-Card CPS (9.0 s) | Full-Card CPS (8.5 s hold) | Max Allowed |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Card 1 (Step 1) | `00:00.0–00:09.0` | `9.0 s` | 66 | 97 | 7.33 | 10.78 | 11.41 | `<= 14.0` |
| Card 2 (Step 2) | `00:09.0–00:18.0` | `9.0 s` | 60 | 91 | 6.67 | 10.11 | 10.71 | `<= 14.0` |
| Card 3 (Step 3) | `00:18.0–00:27.0` | `9.0 s` | 78 | 109 | 8.67 | 12.11 | 12.82 | `<= 14.0` |
| Card 4 (Step 4) | `00:27.0–00:36.0` | `9.0 s` | 49 | 80 | 5.44 | 8.89 | 9.41 | `<= 14.0` |
| **Total Loop** | **`00:00.0–00:36.0`** | **`36.0 s`** | **253** | **377** | — | — | **Peak: 12.82** | **`<= 14.0`** |

- **Approved facts only:** Every body line uses the exact approved text; no marketing slogans, guarantees, ISO classes, or extra rules were added.
- **Audio-free:** Zero audio track, zero SFX, zero voiceover, zero audio references on screen.
- **Under CPS limit:** Peak pace is `12.11 CPS` across `9.0 s` (`12.82 CPS` even with a `0.25 s` fade on each end), comfortably below `14.0 CPS`.
