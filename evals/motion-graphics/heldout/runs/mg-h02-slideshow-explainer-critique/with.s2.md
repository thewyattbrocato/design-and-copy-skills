*Assumptions: 30 fps on ones (`1,050` total frames, `f0–f1049`), muted-first web/social delivery, clean restrained fintech tone, 2×/4K UI source headroom. Sample invoice copy and `#F7F5F2` ground below are placeholders—swap in Alderpay's actual brand tokens and copy.*

## Ranked Audit & Fixes (by impact)

| Rank | Severity | Issue in Current Build | Why It Hurts | Concrete Replacement |
|---|---|---|---|---|
| **1** | **Critical** | **Stop → hold 0.5s → fade to solid white (0.4s / 12f) → fade in from opposite side** | Textbook "slide deck" break: kills momentum, resets eye-trace every cut, forces a full-canvas re-scan, and hits viewers with harsh full-frame luminance dips. (Spaced every few seconds this doesn't trip the 3-flashes/s strobe ceiling, but it still causes fatigue and risks empty seam frames.) | Lock a **persistent solid full-bleed stage background** (`f0–f1049`, e.g. `#F7F5F2`). Delete every white dip. Use the transition ledger below: mid-curve velocity-matched cuts, one geometric match cut, and intentional frame-snapped straight cuts—always keeping eye-trace anchored. |
| **2** | **Critical** | **0.5s (15f) holds vs. 1.6s (48f) of moving/fading** | Viewers spend over 3× more time watching transit (`36f` in + `12f` white fade) than actually reading (`15f`). Invoice figures and captions cannot be read aloud in 15 frames—exhausting to chase. | Invert the ratio: budget every beat as **`entrance + clean still hold + exit`**. Never count wipes or fades as reading time. Target **3.0–4.0s+ still holds** on readable beats (read every line aloud once during the hold as a pass/fail gate), **0.8–1.5s** orientation dwell before demo clicks, and **3.0s+** final CTA hold (here `4.40s`). |
| **3** | **High** | **Uniform linear interpolation over 1.2s (36f) on every card, then dead stop** | Constant per-frame spacing + one identical slow duration makes heavy panels, light rows, and micro badges read like identical weightless plastic on a conveyor belt. `36f` is 2×–3× too slow for UI graphics. | Separate **timing** (frame count) from **spacing** (curve shape) by physical weight class (table below). Replace linear slides with asymmetric ease-out/ease-in curves, `2–5f` staggered follow-through, and tight damped settles (0–3% overshoot max—clean, not rubbery). |
| **4** | **High** | **Four corner icons bobbing continuously behind captions & UI** | Breaks single-focal-action staging, pulls peripheral attention away from invoice numbers during the tiny hold window, and creates constant visual fidgeting. (Auto-playing loops past ~5s with continuous distracting motion also call for a pause control.) | **Stop all idle motion during readable UI holds.** Delete the four corner icons outright for a cleaner invoicing frame—or park at most low-contrast static marks with zero oscillation. |
| **5** | **Medium-High** | **Decimal cut timestamps (`4.37s`, `11.82s`)** | At 30 fps, `4.37s = 131.1f` (straddles `f131` / `4.367s` and `f132` / `4.400s`) and `11.82s = 354.6f` (straddles `f354` / `11.800s` and `f355` / `11.833s`). Outgoing end and incoming start can round differently across encoders, emitting 1-frame blank gaps or double-exposed overlaps missed in preview. | Author every cut and keyframe on **exact integer frames** (`frame / 30`). Quick snap of existing cuts: `f131` (`4.367s`) and `f355` (`11.833s`). Cleaner full rebuild grid: `f135` (`4.50s`) and `f360` (`12.00s`), summing cleanly to `1,050f` (`35.00s`). |
| **6** | **Medium** | **Unchoreographed UI, blur, silent-first & export QA gaps** | Full-screen tiny invoice chrome is unreadable on mobile feeds; synthetic blur smears small numbers; blank frame 0 ruins thumbnails; live previews hide encoder bugs. | See **Demo, Cadence & Export QA** checklist below. |

---

## Weight-Class Timing & Spacing Table (at 30 fps)

Replace the single `36f` linear preset with distinct curves by role:

| Element Role | Alderpay Examples | Timing | Spacing / Curve Profile | Settle / Follow-Through |
|---|---|---|---|---|
| **Heavy / Anchor** | Full app frame, primary container slab | `12–16f` (`400–533 ms`) | Fast entry or steep ease-in on drop, abrupt decel | Zero bounce; crisp stop or `2–4f` shadow tighten |
| **Medium Graphic** | Invoice card, payout panel, headline lockup | `12–18f` (`400–600 ms`) | Strong ease-out (fast early speed peak, short tail—trim creeping 2px tails) | Clean stop (0–2% damped settle max; keep Alderpay calm) |
| **Light / Thin** | Line items, payout rows, helper tags, chips | `8–14f` (`267–467 ms`) | Brisk push with smooth friction-like ease-out | Offset `2–5f` behind parent card (no simultaneous all-in-one-frame slam) |
| **Micro / Signal** | Toggle flip, cursor click press, total rollup, `PAID` badge | `1–4f` (`33–133 ms`) | Near-instant snap (`2f` rise) | Zero float; slow 15f+ ramps make fintech UI feel sluggish |
| **Seam Lead-Out** | Outgoing card on velocity-matched cuts | `4–8f` (`133–267 ms`) | Ease-in acceleration exiting at peak speed | Cut mid-curve—never settle to zero before exiting |

*Practical cubic-bezier starting shapes (if code-rendered): strong ease-out `cubic-bezier(0.16, 1, 0.3, 1)` for medium/light arrivals; ease-in `cubic-bezier(0.7, 0, 0.84, 0)` for `6f` velocity-matched lead-outs. Tune visually against the speed graph so tails stay tight.*

---

## Replacement 35s Shot Sheet (`1,050` frames @ 30 fps)

Every cut lands on an exact integer frame (`f0`, `f135`, `f360`, `f540`, `f720`, `f900`, `f1050`) over a **locked persistent stage** (e.g., `#F7F5F2`).

| Beat & Frames (`Time`) | Dur | Single Focal Action & Choreography | Timing / Spacing | Clean Still Hold | Seam Out | Muted On-Screen Read (placeholder) |
|---|---|---|---|---|---|---|
| **1. Hook**<br>`f0–f135` (`0.00–4.50s`) | `135f`<br>(`4.5s`) | Frame 0 opens **fully populated** (no fade-in/white thumbnail): invoice card `"OVERDUE · $3,200"`. Tag snaps in `f18–f24`. `f129–f135` lead-out accelerates left (`-x`). | Card seated at `f0`; tag `6f` brisk ease-out (`f18–f24`); lead-out `6f` ease-in (`-x`). | `f24–f129`<br>**`105f` (`3.50s`)** | Mid-curve velocity match (`-x`) | *"Invoicing built for shoots, not spreadsheets."* |
| **2. Build Invoice**<br>`f135–f360` (`4.50–12.00s`) | `225f`<br>(`7.5s`) | Blank shoot invoice glides in (`f135–f153`), orient dwell (`f153–f183`, `30f`), smooth camera zoom into line items (`f183–f201`, `18f`), brisk synthetic typing fills `"Wedding — $2,800"` + `"Travel — $400"` (`f201–f243`, `42f`), total updates `$3,200` (`f243–f247`). Lead-out pushes into Send pill (`f354–f360`). | Lead-in `18f` ease-out (`-x`); zoom `18f` ease-in-out with margin; typing ~`2–3f/char`; total `4f` micro snap; lead-out `6f` `+scale`. | `f247–f354`<br>**`107f` (`3.57s`)** | Geometric match cut (`+scale` on Send pill) | *"Build a shoot invoice in seconds."* |
| **3. Deposit & Auto-Remind**<br>`f360–f540` (`12.00–18.00s`) | `180f`<br>(`6.0s`) | Send pill morphs into payment schedule card (`f360–f375`), orient dwell (`f375–f405`, `30f`), enlarged cursor arcs to `"Auto-remind"` toggle (`f405–f423`), hover dwell (`f423–f430`, `7f`), tactile press (`f430–f435`, `5f`) flips toggle on in `3f`. | Expand `15f` damped ease-out; curved pointer `18f` ease-out; press scales to 85–90% (`5f`); switch `3f` snap. | `f435–f540`<br>**`105f` (`3.50s`)** | Intentional straight cut (eye-trace locked) | *"Deposits + polite reminders, automated."* |
| **4. Client Pays**<br>`f540–f720` (`18.00–24.00s`) | `180f`<br>(`6.0s`) | Client pay view sits in same center zone (no eye jump). Orient dwell (`f540–f570`, `30f`), cursor arcs to `"Pay $1,600 deposit"` (`f570–f585`), hover (`f585–f592`, `7f`), press (`f592–f597`, `5f`), `"PAID"` badge snaps in (`f597–f601`). Lead-out accelerates up (`-y`, `f714–f720`). | Cursor `15f` ease-out; press `5f`; `PAID` badge `4f` micro snap (zero bounce); lead-out `6f` ease-in (`-y`). | `f601–f714`<br>**`113f` (`3.77s`)** | Mid-curve velocity match (`-y`) | *"Clients pay in one tap—no account needed."* |
| **5. Payout Ledger**<br>`f720–f900` (`24.00–30.00s`) | `180f`<br>(`6.0s`) | Payout summary glides up (`-y`, `f720–f736`), Row 1 trails (`f724–f738`), Row 2 trails (`f728–f742`). Zero idle bobbing; calm register beat. | Primary `16f` ease-out (`-y`); rows `14f` each, staggered `4f` apart. | `f742–f900`<br>**`158f` (`5.27s`)** | Intentional straight cut | *"Every deposit and payout tracked automatically."* |
| **6. Close & CTA**<br>`f900–f1050` (`30.00–35.00s`) | `150f`<br>(`5.0s`) | Wordmark + one-line prop settle in place (`f900–f916`); CTA button + URL trail `4f` behind (`f904–f918`). Fully opaque end hold—no fade-out. | Lockup `16f` ease-out; CTA `14f` ease-out (`4f` stagger). | `f918–f1050`<br>**`132f` (`4.40s`)** | End hold (matches poster/fallback) | *"Alderpay · Start free at alderpay.com"* |

*Sum check: `135 + 225 + 180 + 180 + 180 + 150 = 1,050` frames (`35.00s` exact).*

---

## Transition & Direction Ledger

| Seam Frame (`Time`) | Outgoing Action & Vector | Cut Type | Incoming Action & Vector | Anchor / Ground |
|---|---|---|---|---|
| `f135` (`4.50s`) | Overdue card accelerates left (`-x`) | Mid-curve velocity match | Invoice editor glides left (`-x`) to center | Shared `#F7F5F2` stage |
| `f360` (`12.00s`) | Send pill scales up (`+scale`) | Geometric match cut | Pill expands into payment-schedule card | Center pill bounding box |
| `f540` (`18.00s`) | Holds completely still | Intentional straight cut | Client pay card seated in place | Same upper-center card frame |
| `f720` (`24.00s`) | Paid view accelerates up (`-y`) | Mid-curve velocity match | Payout ledger glides up (`-y`) to center | Shared `#F7F5F2` stage |
| `f900` (`30.00s`) | Holds completely still | Intentional straight cut | Final lockup resolves in place | Locked background |

*(Notice: zero direction reversals and zero white dips across all five seams.)*

---

## Demo, Cadence & Export QA Checklist

- **Cadence & motion blur:** Keep **30 fps on ones** (balanced web/social size and vector crispness; bump to **60 fps** only if pointer arcs/scrolls still step and file size allows). Set motion blur to **off or minimal (`0°–90°`)** on invoice text, amounts, and UI labels so numerals stay sharp; apply **~180° shutter** only to fast positional camera sweeps/lead-outs if stepping appears.
- **Software demo polish:** Capture/render UI at **2× / 4K source** so zoomed fields stay razor-sharp; enlarge cursor **1.5×–2×** with subtle contrast shadow/ring; move cursor on **gentle curved arcs** (never straight-line jumps); leave comfortable breathing margin on zooms; run **one focal action at a time** (never pan + click + pop a toast simultaneously).
- **Accessibility & muted-first:** No frame flashes near 3/s (and avoid saturated red strobes); include a **pause/stop control** for any auto-playing web loop past ~5s; ship a static **`prefers-reduced-motion`** fallback (e.g., settled Beat 4 or Beat 6 still); keep every core claim readable on screen with captions/transcript.
- **Post-export MP4 QA (never trust live preview alone):** Bundle/await fonts (`document.fonts.ready`) and local assets before capture. From the **final exported MP4**, extract a labeled contact sheet (e.g., via `ffmpeg`) and inspect:
  - **Frame 0 / poster:** populated, styled, legible—never white or mid-fade.
  - **Every seam (`cut - 1`, `cut`, `cut + 1`):** `f134/135/136`, `f359/360/361`, `f539/540/541`, `f719/720/721`, `f899/900/901` — zero 1-frame gaps, zero opacity dip valleys (if ever cross-fading two opaque layers, keep outgoing at 100% underneath while incoming fades in on top), intact direction/anchor.
  - **Mid-motion & mid-hold frames:** crisp invoice numbers, safe mobile margins, no clipping, zero corner wobble.
  - **Final frame (`f1049`):** fully opaque settled CTA.
  - **1× muted watch-through:** read every caption aloud inside its clean still hold without rushing.

*(If you share target aspect ratio—16:9 web vs. 9:16 social—and whether voiceover is present, hold lengths and safe-margin framing can be tightened further.)*
