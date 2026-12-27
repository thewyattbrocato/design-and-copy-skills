Your video feels both **stiff** and **exhausting** because two separate problems are stacked together:

1. **Why it feels stiff (and like a slide deck):** Every scene runs the same mechanical cycle—`1.2s` linear travel → complete dead stop → identical reset. There is no weight, no momentum transfer between scenes, and no shot variety.
2. **Why it feels exhausting:** The viewer gets hit with **inverted readability math** (`1.2s` in + `0.5s` hold + `0.4s` whiteout = `2.1s`, where **at least 76% of the cycle is transition filler** and only **24%** is still enough to read), blinding **full-screen white flashes**, **left-right eye whiplash** across cuts, and **four bobbing corner icons** constantly pulling peripheral attention while they try to read captions and invoice data.

---

## Audit & Fixes (Ranked by Viewer Impact)

### 1. Critical — Full-screen whiteouts (`0.4s`) + opposite-side re-entries
* **What's wrong:** Fading to solid white for `12f` creates a hard luminance flash and wipes visual memory every few seconds. Entering the next scene from the **opposite side** then forces the viewer's eyes to sweep across the entire frame to re-acquire the focal point after being flash-reset. That combination is the #1 driver of eye fatigue and "PowerPoint deck" pacing.
* **Fix:** Delete every dip-to-white. Connect scenes with **continuous directional flow** and **shared-element handoffs**:
  * **Lock screen direction:** Pick one forward axis (typically **right → left** camera drift, so new content enters from the right, matching left-to-right reading). Break it only for an intentional contrast beat (e.g., pulling out to a wide dashboard).
  * **Replace whiteouts with 3 transition types:**
    * *Shared-element morph (`10–14f` / `0.33–0.47s`):* e.g., a photo thumbnail glides and scales directly into the invoice header slot.
    * *Continuous camera pan/zoom (`12–16f` / `0.40–0.53s`):* move the canvas itself (`scale`/`translate`) so Scene A pushes off as Scene B pulls in on the same background.
    * *Action match-cut (`0f` hard cut):* click **Send Invoice** on desktop → cut cleanly on the press frame to the client's phone screen.
  * Avoid flashing pure `#FFFFFF` as a transition surface; stay on one persistent canvas tone (e.g., warm light paper or dark studio slate—whatever matches Alderpay's palette).

### 2. Critical — `1.2s` (`36f`) linear card moves + dead complete stops
* **What's wrong:** Linear interpolation has constant velocity and zero mass, so cards look like robotic wipes dragged across rails. At `1.2s`, they also linger too long before becoming readable. Note the spec contradiction too: *"linear interpolation over 1.2s, eases to a complete stop"* implies either a linear ramp slamming straight into `velocity = 0`, or a bolted-on easing tail at the end of a flat move—both read as unnatural. Stopping *everything* to zero velocity between scenes then kills all sense of life and continuity.
* **Fix:** Replace `1.2s` linear moves with **one continuous asymmetric curve** over **`10–15f` (`0.33–0.50s`)**, staggered siblings, and **active UI state instead of dead freezes**:
  * **Cards & panels (no bounce—financial tools should feel calm and trustworthy):**
    * CSS / Remotion / Lottie: `cubic-bezier(0.22, 1, 0.36, 1)` over `12f` (`0.40s`), or a near-critically damped spring: `stiffness: 260, damping: 30, mass: 1` (damping ratio `ζ ≈ 0.93`, virtually zero overshoot). Use `damping: 32` (`ζ ≈ 0.99`) for strict zero-bounce.
    * After Effects Graph Editor: fast initial speed, outgoing influence `~15–20%`, incoming speed `0`, incoming influence `~75–85%` (fast departure, long soft settle).
  * **Secondary elements (line items, caption lines):** `2–4f` (`67–133ms`) stagger, shorter travel distance (`16–32px` translate + `opacity 0 → 1` over the first `6–8f`, *not* full-screen slide-ins).
  * **Exits (when not carried by a camera pan):** faster than entrances—`6–9f` (`0.20–0.30s`) with `cubic-bezier(0.4, 0, 1, 1)`.
  * **Playful micro-accents only (e.g., `Paid` checkmark/stamp):** `stiffness: 300, damping: 26, mass: 1` (`ζ ≈ 0.75`, subtle `~2.8%` overshoot) over `8–10f`.
  * **Eliminate dead stops without adding clutter:** While a card sits "held," keep *functional* motion subtle and alive—a slow camera push (`100% → 103–105%` across the whole hold, linear on purpose for a steady lens creep), a cursor glide, a row highlight, or a dollar total ticking up.

### 3. Critical — `0.5s` (`15f`) holds (unreadable content window)
* **What's wrong:** After a `~200–250ms` eye saccade from the moving card to the text, viewers have roughly **`0.25s`** left to read captions *and* scan an invoice UI. That forces anxious skimming and exhausts viewers. Over `35s`, cutting entrance fat (`36f → 12f`, saving `24f`) and killing whiteouts (`12f → 0f`) immediately frees **`1.2s` (`36f`) per scene** to put directly into comprehension.
* **Fix:**
  * **Minimum settled hold:** **`1.8–3.0s` (`54–90f`)** per key message—start the clock once captions reach `~85–90%` legibility, not on frame 1 of entrance.
  * **Caption budget rule:** Max **4–7 words** per on-screen caption (`~0.25–0.30s` per word + `0.5s` breathing buffer). Never ask the viewer to read a full sentence *while* invoice numbers are simultaneously sliding in.
  * **End card hold:** **`3.5–4.5s` (`105–135f`)** static lockup (logo + value line + URL/CTA).

### 4. High — Four continuously bobbing corner icons
* **What's wrong:** Peripheral vision is wired to flag continuous, uncorrelated motion. Having four decorative icons bobbing nonstop in every corner creates permanent **competing motion hierarchy**—viewers' eyes keep getting tugged off the captions and invoice line items. It also makes the frame feel restless (zero visual quiet) and cheapens credibility for freelance photographers, who are unusually sensitive to clutter and bad composition.
* **Fix:** **Delete all four corner icons outright.** Never put looping ambient motion in the same frame as dense text or UI.
  * **Better photographer-native alternative (if you want visual personality):** Use thin **camera-viewfinder corner brackets** (`1–1.5px` stroke) *only* as a purposeful transition motif—they appear briefly to frame a client photo, snap inward to become the invoice card border, and **disappear or lock completely still** while text is on screen.
  * Keep negative space quiet; let the invoice UI and photography be the visual texture.

### 5. High — Monotonous single-recipe scene structure ("every scene moves its cards in")
* **What's wrong:** Even with smooth springs and no whiteouts, doing the exact same card-entrance choreography on every beat still reads as a polished template/deck.
* **Fix:** Direct **shot variety and visual contrast** across scenes:
  * Alternate **framing scale:** tight detail crop (one button or `50% Retainer` row) → full UI card → mobile device payoff → wide studio dashboard.
  * Vary **reveal mechanism:** slide-and-settle for Scene 2, horizontal camera pan for Scene 3, hard match-cut for Scene 4, zoom-out reveal for Scene 5.
  * **Maximum 1 focal action at a time:** If the caption animates in, wait `4–6f` before the invoice row moves (or let the invoice settle first, then fade the caption calmly beneath).

### 6. Medium — Decimal cut times (`4.37s`, `11.82s`) off the 30fps grid & beat
* **What's wrong:** At `30fps` (`1f = 0.0333s`), decimal timestamps land *between* frames:
  * `4.37s × 30 = 131.1` frames (nearest integer: `f131 = 4.367s`; `f132 = 4.400s`).
  * `11.82s × 30 = 354.6` frames (nearest integer: `f354 = 11.800s`; `f355 = 11.833s`).
  * `11.82s − 4.37s = 7.45s = 223.5` frames (odd, un-rhythmic interval).
  Off-grid keys cause single-frame pops, inconsistent ease sampling, rounded-duration jitter, and subtle audio/caption drift.
* **Fix:** Author **all** cuts and keyframes in **integer frame indices** (`0–1049` for `35.0s = 1050f`), never floating-point seconds—and lock scene changes to a 30fps-friendly music BPM or voiceover breath/consonant:

  | Tempo | 1 Beat | Half-Beat | 1 Bar (4/4) | Fit to 35.0s (`1050f`) | Feel for Alderpay |
  | :--- | :--- | :--- | :--- | :--- | :--- |
  | **90 BPM** | `20f` (`0.667s`) | `10f` (`0.333s`) | `80f` (`2.667s`) | `51` beats (`1020f`) + `30f` resolve | Calm, editorial |
  | **100 BPM** | `18f` (`0.600s`) | `9f` (`0.300s`) | `72f` (`2.400s`) | `56` beats (`1008f`) + `42f` resolve | Confident, modern |
  | **120 BPM** | `15f` (`0.500s`) | `7.5f` *(skip)* | `60f` (`2.000s`) | `70` beats (`1050f`) **exact** | Brisk, punchy |

  *Note on frame rate:* **Keep 30fps**—don't jump to 60fps expecting it to cure stiffness. At 30fps, clean easing, integer snapping, and readable holds look sharp and editorial; 60fps won't fix linear curves or whiteouts.

### 7. Low (Polish) — Surface & numeric hygiene for an invoicing app
* **Tabular numerals:** Set `font-variant-numeric: tabular-nums` on every dollar amount and line item so totals don't wiggle horizontally during updates or count-ups.
* **Micro-blur discipline:** Only add subtle directional motion blur on fast camera pans (`>40px/frame`), never on static UI cards or captions—keep typography razor-sharp.
* **Optional audio-visual lock:** Pair only key state shifts (not every card) with restrained foley—a quiet mechanical click on **Send**, a soft muted chime on **Paid**—landed on the exact frame of visual contact.

---

## Before vs. After Summary (`30fps`)

| Property | Current | Replacement |
| :--- | :--- | :--- |
| **Card entrance** | `1.20s` (`36f`), linear | `0.33–0.50s` (`10–15f`), `cubic-bezier(0.22, 1, 0.36, 1)` or `ζ ≈ 0.93` spring; `2–4f` stagger |
| **Hold / read window** | `0.50s` (`15f`), dead stop | `1.80–3.00s` (`54–90f`) with subtle `100% → 104%` camera push or active UI step |
| **Scene transition** | `0.40s` (`12f`) solid white flash | `0f` match-cut, `10–14f` shared-element morph, or `12–16f` camera pan (no whiteout) |
| **Entry direction** | Flips left/right every scene | Consistent right → left progression (broken only for intentional contrast) |
| **Ambient decor** | 4 bobbing corner icons, always on | Removed (optional viewfinder brackets appear on transition only, then vanish) |
| **Cut timestamps** | Decimals (`4.37s`, `11.82s`) | Integer frame indices locked to BPM / VO (e.g., `f135` = `4.50s`, `f330` = `11.00s` or `f360` = `12.00s`) |
| **Readability ratio** | `~24%` read / `~76%` filler | `~70–80%` readable content / `~20–30%` purposeful motion |

---

## Drop-In 35-Second (`1,050f`) Blueprint at `30fps` / `120 BPM`

One beat = `15f` (`0.50s`). Sum: `135 + 195 + 195 + 195 + 180 + 150 = 1,050f` (`70` beats exact; no decimal cuts). Swap to `90` or `100 BPM` multiples if you want a calmer track.

| Scene | Frame Range (Time) | Duration | Shot / Framing | Transition *Out* | Motion & Hold Strategy |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Hook** | `f0–f135` (`0.00–4.50s`) | `135f` (`9` beats) | Tight photo shoot + messy thread tension | `12f` viewfinder-frame morph into invoice | Caption settles by `f18`; clean `2.8s+` read while tension cue builds; no corner icons |
| **2. Build Invoice** | `f135–f330` (`4.50–11.00s`) | `195f` (`13` beats) | Full invoice card, same canvas plane | `14f` horizontal camera pan (right → left) | Photo thumbnail lands in header; 3 line items stagger in (`3f` gap); slow `100% → 104%` push across `~3.5s` read |
| **3. Deposit & Send** | `f330–f525` (`11.00–17.50s`) | `195f` (`13` beats) | Mid close-up on `50% Retainer` + **Send** button | `0f` hard match-cut on button press | Cursor glides & presses; active highlight settles smoothly; `~3s` comfortable read |
| **4. Client Pays** | `f525–f720` (`17.50–24.00s`) | `195f` (`13` beats) | Mobile screen (breaks desktop card monotony) | `14f` zoom-out reveal (`1.18 → 1.0`) | One tap → `Paid` stamp pops (`ζ ≈ 0.75`, `10f`); calm payoff hold |
| **5. Studio Tracker** | `f720–f900` (`24.00–30.00s`) | `180f` (`12` beats) | Wide 3-row tracker (`Shot · Due · Paid`) | `10f` calm dissolve / canvas shift (no flash) | Row flips `Pending → Paid`; `tabular-nums` total ticks up in `12f`; `~3s` clean read |
| **6. End Card / CTA** | `f900–f1050` (`30.00–35.00s`) | `150f` (`10` beats) | Centered logo, tagline, URL | — | Everything settled by `f924`; **`4.2s` (`126f`) completely still** closing lockup |

### Minimal Timing Token Spec (CSS / Code-Based Motion Tools)

```ts
export const FPS = 30;
export const TOTAL_FRAMES = 1050; // 35.00s exact

// Always store integer frames, convert only for display
export const CUTS = [0, 135, 330, 525, 720, 900, 1050] as const;

export const MOTION = {
  cardEnterFrames: 12,     // 0.40s (was 36f linear)
  exitFrames: 8,           // 0.27s
  morphFrames: 12,         // 0.40s shared-element or pan
  staggerFrames: 3,        // 0.10s between sibling rows
  minHoldFrames: 60,       // 2.00s readable minimum (was 15f)
  easeOut: [0.22, 1, 0.36, 1] as const,
  easeIn:  [0.4, 0, 1, 1] as const,
  easeCam: [0.4, 0, 0.2, 1] as const,
  springCard:  { stiffness: 260, damping: 30, mass: 1 }, // ζ ≈ 0.93 (no bounce)
  springBadge: { stiffness: 300, damping: 26, mass: 1 }, // ζ ≈ 0.75 (~2.8% snap)
};
```

---

## Suggested Fix Order (Fastest Win First)
1. **Remove all 4 corner icons** and **delete every `0.4s` whiteout** — immediately eliminates most visual exhaustion in minutes.
2. **Swap `1.2s` linear curves for `12f` `easeOut` / `springCard`** and **unify screen direction** (right → left).
3. **Reallocate the freed ~`1.2s` per scene** into readable `2–3.5s` holds with `100% → 104%` micro-drift or active UI clicks.
4. **Snap all cuts/keyframes to integer `30fps` frames** aligned to your track's BPM (replacing `4.37s` and `11.82s`).
5. **Break scene symmetry** with 1–2 shot-scale changes (close-up, phone match-cut, wide tracker) and `tabular-nums` polish.

If you'd like to share what tool you're building this in (After Effects, Remotion, Motion Canvas, Framer, etc.), I can turn the blueprint and spring curves into exact tool-ready keyframes or code.
