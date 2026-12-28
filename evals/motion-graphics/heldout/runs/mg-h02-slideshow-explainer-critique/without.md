Every symptom you described reinforces the same two problems: **slide-deck pacing** (linear travel, hard stops, blank resets) and **visual exhaustion** (white flashes, peripheral bobbing, full-width eye whips). Here is the audit, ranked from highest impact to lowest, followed by concrete replacements and a rebuilt 35-second (1,050-frame) structure at 30fps.

---

### Ranked Audit & Fixes

#### 1. Dip-to-solid-white transitions (`0.4s` / `12f`) — **Highest impact**
- **What's wrong:** Repeatedly fading to `#FFFFFF` causes pupil/luminance fatigue, creates a hard "next slide" reset that breaks the invoicing story, and wastes runtime. Across 5 transitions, just the `0.4s` fade-out burns **2.0s (6%)** of a 35s spot; paired with an incoming `0.4s` fade-in, up to **4.0s (11%)** is spent in washed-out transition.
- **Replace with:**
  - **Delete every dip-to-white.** Keep one comfortable, persistent canvas behind the whole film (e.g., warm gallery paper `#F7F5F2` or soft stone `#EFECE7` rather than sterile `#FFFFFF` flashes).
  - **Shared-element match cuts (`10–14f` / `0.33–0.47s`):** Keep the *same* invoice card alive and morph its state/framing (shoot summary → composer → client view → paid row). That literally shows one invoice moving through Alderpay.
  - **Direct hard cuts on action (`0f`):** Cut straight from a button press (`Send`) on frame `N` to the client's phone view on frame `N+1`.
  - **Directional push (`10–12f` / `0.33–0.40s`):** Only for genuine location/step jumps, using `cubic-bezier(0.65, 0, 0.35, 1)` with light motion blur (180° shutter) during the fastest 3–4 frames. Reserve a brand-shape wipe or cross-dissolve (`8–10f`) for **one** chapter break or the end card.

#### 2. `1.2s` (`36f`) linear entrances with a late stop — **Core "stiff slide deck" feel**
- **What's wrong:** Moving cards linearly over `1.2s` reads as mechanical and sluggish (no mass, no anticipation, constant "PowerPoint Fly In" velocity), and braking only at the tail feels like hitting a brake pad. Worse, `36f` just to enter steals reading time from every scene.
- **Replace with:**
  - **Primary UI/card entrances:** **`10–14f` (`0.33–0.47s`)** with a fast start and long, clean settle:
    - CSS / Remotion: `cubic-bezier(0.16, 1, 0.3, 1)` (expo-out feel, zero bounce)
    - After Effects speed graph: outgoing influence `0–15%`, incoming influence `75–90%`
    - Spring (if using Remotion/Framer): `stiffness: 280–320, damping: 26–30, mass: 1` (crisp fintech settle, no rubbery overshoot)
  - **Secondary elements (line items, chips, captions):** **`6–9f` (`0.20–0.30s`)**, staggered **`2–4f` (`0.07–0.13s`)** apart so motion overlaps instead of queueing one by one.
  - **Shorten travel distance:** Slide **`24–64px`** max with opacity ramping over the first `6f`, rather than hauling cards in from off-screen edges.
  - **Net win:** Frees **`0.73–0.87s` (`22–26f`) per scene** for actual UI clarity and breathing room.

#### 3. Four continuously bobbing corner icons — **Instant fatigue reduction, lowest effort**
- **What's wrong:** Peripheral vision automatically tracks moving targets. Four looped icons in the corners force viewers to fight four distractors while trying to parse small invoice numbers and captions. It also kills stillness (no motion hierarchy), reads like generic SaaS template filler, and crowds the safe zone for 9:16/feed crops.
- **Replace with:**
  - **Delete all four corner bobbers.** Leave the corners quiet so negative space frames the invoice UI.
  - **Ground texture in photography instead:** Use 1–2 restrained, stationary (or transition-only parallax) shoot thumbnails tied *inside* the invoice itself—matching Alderpay's actual audience.
  - **One focal mover at a time:** If you want an accent icon (e.g., shutter mark or `Paid` checkmark), animate it **once** in response to a UI event (`8f` / `0.27s` draw-on), then **lock it still**.

#### 4. Opposite-side alternating entrances — **Stops eye ping-pong**
- **What's wrong:** Flipping left → right → left → right forces full-width saccades on every cut to re-acquire the subject, which wears viewers out inside 15 seconds. It also scrambles spatial grammar: alternating directions feel arbitrary rather than sequential.
- **Replace with:**
  - **Pick one forward axis for the entire 35s:** Default to **left-to-right progression** (exit left `-x`, next enters right `+x`, like advancing along a timeline/contact sheet) or gentle **upward/Z-depth drift** inside a centered stage.
  - **Anchor the eyeline:** Keep the focal point (invoice total, key button, or headline) landing in roughly the same screen coordinates across cuts (e.g., short caption stays in the left 35% column, invoice UI stays in the right 60%—or centered throughout).
  - **Earn any reversal:** Use a right-to-left (`←`) move at most **once**, when the story genuinely reverses (e.g., client pays `→` money arrives back in the photographer's payout balance).

#### 5. Complete dead stops + `0.5s` (`15f`) holds — **Fixes choppy pacing & unreadability**
- **What's wrong:** `0.5s` fails in both directions: it is **too long as dead air** between staggered beats inside a scene, yet **too short to read** a caption plus an invoice layout (viewers average ~3–4 words/second *before* parsing dollar amounts and line items). Stopping to velocity `0` before every transition also creates start-stop stutter.
- **Replace with:**
  - **Readable hold rule:** Give finished caption + UI states **`1.2–2.0s` (`36–60f`)** to land (rough floor: `0.3s × word count + 0.5s buffer`). Give the final CTA/logo card **`≥2.0s` (`60f+`)** dead-still.
  - **Alive holds, not fidgety ones:** Keep the *focal* story moving gently during long invoice reads—e.g., a slow `1.00 → 1.03` scale drift across the scene, a line item populating, or `Sent → Viewed → Paid` flipping—while supporting UI and captions stay completely legible and stationary.
  - **Overlapping handoffs:** Start the exit (`6–9f`) and next scene's entrance simultaneously so momentum carries across beats with zero dead gap.

#### 6. Decimal cut times (`4.37s`, `11.82s`) at `30fps` — **Technical cleanliness & rhythm**
- **What's wrong:** At `30.00fps`, one frame is `0.0333s` (`33.33ms`), so decimal timestamps miss integer frames:
  - `4.37s × 30 = 131.1f` (falls between `f131 = 4.367s` and `f132 = 4.400s`)
  - `11.82s × 30 = 354.6f` (falls between `f354 = 11.800s` and `f355 = 11.833s`)
  - Un-snapped floats cause unpredictable rounding—leading to 1-frame pops, stray flash frames where background and card disagree by 1 frame, and erratic pacing (`7.45s` gap feels arbitrary once audio/VO enters).
- **Replace with:**
  - Work exclusively in **integer frames** (or `HH:MM:SS:FF` at locked **`30.00fps`**, not mixed `29.97`/`30`).
  - **Quick nearest-frame snap** (if preserving current rough timing):
    - `4.37s` → **`f131`** (`00:00:04:11`, `4.367s`) or clean tenth **`f132`** (`00:00:04:12`, `4.400s`)
    - `11.82s` → **`f355`** (`00:00:11:25`, `11.833s`) or clean tenth **`f354`** (`00:00:11:24`, `11.800s`)
  - **Better — snap to a beat grid whose beats are exact 30fps integers:**
    - **120 BPM:** `1 beat = 0.50s = 15f` · `1 bar = 2.00s = 60f` · `35.0s = 1,050f = 70 beats` exact. (Nearest beat snaps: `4.37s → f135 / 4.500s`, `11.82s → f360 / 12.000s`.)
    - **100 BPM:** `1 beat = 0.60s = 18f` · `1 bar = 2.40s = 72f`
    - **90 BPM:** `1 beat = 0.667s = 20f` · `1 bar = 2.667s = 80f`

---

### Motion System Cheat Sheet (`30.00fps`)

| Role | Duration | Curve / Behavior | Rule |
|---|---|---|---|
| Micro / icon accent | `6–8f` (`0.20–0.27s`) | `cubic-bezier(0.16, 1, 0.3, 1)` | Trigger once on UI event, then stop |
| Secondary row / chip | `6–9f` (`0.20–0.30s`) | Same ease-out, `2–4f` stagger | Travel `12–28px` max |
| Primary card / UI move | `10–14f` (`0.33–0.47s`) | `cubic-bezier(0.16, 1, 0.3, 1)` or spring `(280, 28, 1)` | Travel `24–64px`, no bounce |
| Shared-element / push | `10–12f` (`0.33–0.40s`) | `cubic-bezier(0.65, 0, 0.35, 1)` | 180° shutter blur on push only |
| Ambient life during read | Full scene hold | Linear `scale 1.00 → 1.03` | Only gentle push or 1 UI state flip |
| Caption / UI readable hold | `36–60f` (`1.20–2.00s`) | Static text | Never fade out early |

---

### Sample Rebuilt 35s Timeline (1,050 frames @ 30fps, 120 BPM)

Every cut lands on a whole second (`30f`) and a downbeat/beat (`15f`), replacing the old `4.37s` and `11.82s` marks:

| Scene | Frames (Timecode) | Length | Action & Continuity | Transition Out |
|---|---|---|---|---|
| **1. Hook** | `0–119` (`00:00:00:00`) | `120f` (`4.0s`) | Shoot photo pulls back gently (`1.00→1.03`) behind short hook line. | Match-cut photo into invoice header (`10f`) |
| **2. Build** | `120–329` (`00:00:04:00`) | `210f` (`7.0s`) | Invoice shell stays centered; line items stagger in (`3f` apart, `10f` ease-out); total updates; holds readable. | Hard cut on `Send` tap (`0f`) |
| **3. Send** | `330–509` (`00:00:11:00`) | `180f` (`6.0s`) | Forward left-to-right push reveals client-view invoice on phone mockup; subtle status settle. | Same card morphs to `Paid` (`10f`) |
| **4. Paid** | `510–689` (`00:00:17:00`) | `180f` (`6.0s`) | Single checkmark draw-on (`8f`) + `Sent → Paid` flip, then stillness; optional single `←` payout chip arrival. | Smooth zoom-out into list (`12f`) |
| **5. Overview** | `690–899` (`00:00:23:00`) | `210f` (`7.0s`) | Paid invoice nests into dashboard alongside 2 other shoot rows (`Paid`, `Deposit Paid`); readable hold. | Soft cross/scale resolve (`10f`) |
| **6. End Card** | `900–1049` (`00:00:30:00`) | `150f` (`5.0s`) | Alderpay wordmark + 1-line CTA land in `12f`; dead-still hold for final `3.0s+` (`90f+`). | End (`1050f` / `35.0s`) |

*(Audio tip: once cuts sit cleanly on `15f` multiples, a single soft shutter click or tactile UI tap on `f120`, `f330`, and `f510` will carry more perceived polish than any decorative motion ever could.)*
