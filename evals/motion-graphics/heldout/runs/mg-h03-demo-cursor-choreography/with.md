**Defaults:** **30 fps** frame grid (`600` integer frames, indices `0–599`, **20.00 s** exact; double frame counts for `60 fps`), muted-first phone playback, restrained utilitarian tone (zero bouncy overshoot on UI chrome), **re-captured at 2× / 4K (`3840×2160`) or rendered from live DOM/vector** before exporting 1080p so zoomed labels stay razor sharp (zooming a raw 1080p raster degrades text).

---

### Frame-aligned shot sheet (20.00 s / 600 frames at 30 fps)

*(The 5 interactions map into 7 beats so camera moves, cursor travel, typing, and holds never compete.)*

| Beat | Time (s) | Frames (len) | Camera zoom / framing | Focal action & timing | Clean still hold | Muted-first label |
|---|---|---|---|---|---|---|
| **1. Orient** | `0.00–1.50` | `0–44` (`45 f`) | `1.0×` wide (full Kestrel table; `BRK-408` at qty `14` visible) | Static poster-ready opening frame; cursor parked off controls, zero idle motion | `45 f` (`1.50 s`) | *(app UI only)* |
| **2. Click Search** | `1.50–3.60` | `45–107` (`63 f`) | Push `1.0× → 1.9×` onto search bar + top table rows (`45–71`, `27 f`) | Cursor arcs in (`72–91`, `20 f`) → hover dwell (`92–99`, `8 f`) → click press (`100–103`, `4 f`) → micro-settle (`104–107`, `4 f`) | `8 f` hover | `1. Search SKU` |
| **3. Type `'BRK-408'`** | `3.60–6.20` | `108–185` (`78 f`) | Locked `1.9×` (search bar + first row inside comfortable margin) | Clean typing at `3 f/char` (`108–128`, `21 f`) → filtered row resolves (`129–140`, `12 f`) | `45 f` (`1.50 s`) | `Filter: BRK-408` |
| **4. Open `'Adjust Stock'`** | `6.20–9.90` | `186–296` (`111 f`) | Pan right along `BRK-408` row, `1.9× → 2.0×` (`186–215`, `30 f`) | Cursor arcs in (`216–237`, `22 f`) → hover dwell (`238–246`, `9 f`) → click press (`247–250`, `4 f`) → modal opens (`251–266`, `16 f`) | `30 f` (`1.00 s`) | `2. Adjust Stock` |
| **5. Change `14 → 22`** | `9.90–14.20` | `297–425` (`129 f`) | Center push onto modal, `2.0× → 2.15×` (`297–320`, `24 f`; both Qty and `Save` stay in frame) | Cursor arcs (`321–338`, `18 f`) → hover (`339–345`, `7 f`) → click/select `14` (`346–349`, `4 f`) → pre-type hold (`350–367`, `18 f`) → type `22` at `4 f/char` (`368–375`, `8 f`) | `50 f` (`1.67 s`) on `22` | `3. 14 → 22 (+8)` |
| **6. Click `'Save'`** | `14.20–16.30` | `426–488` (`63 f`) | Locked `2.15×` through submit; ease back `2.15× → 1.70×` (`465–488`, `24 f`) | Cursor arcs (`426–445`, `20 f`) → hover (`446–453`, `8 f`) → click press (`454–457`, `4 f`) → submit snap (`458–464`, `7 f`) → modal closes (`465–478`, `14 f`) as camera pulls out and cursor exits/fades (`465–475`) | `8 f` hover | `4. Save changes` |
| **7. Confirm & Hold** | `16.30–20.00` | `489–599` (`111 f`) | Locked `1.70×` framing `BRK-408` row (`22`) + confirmation toast | Toast enters (`489–498`, `10 f`); row cell flips `14 → 22` at `492` (`3 f` follow-through) with single-pass tint settling by `515` (`17 f`) | `84 f` (`2.80 s`) pure still | `Saved · Qty 22` |

*(Optional: keep the muted-first step label as a small high-contrast pill in a fixed safe-margin corner so it never overlaps controls or phone player chrome.)*

---

### Choreography rules by layer

#### 1. Cursor & clicks (replacing straight jumps + instant clicks)
- **Scale & contrast:** Enlarge the pointer **`1.75×`** (baseline `1.5×–2.0×`) with a soft contrast shadow / subtle light halo so it reads on both light tables and dark primary buttons.
- **Paths & curves (light UI element):** Never linear. Use **gentle Bézier arcs** (slight vertical bow ~8–18 px at 1× scale) with brisk **ease-out** spacing (`cubic-bezier(0.22, 1, 0.36, 1)`) over **`18–22 f`** (`0.60–0.73 s`), trimming dead creeping tails.
- **Pre-click hover dwell:** Hold on every clickable target for **`7–9 f`** (`233–300 ms`) so Kestrel's hover state (border/fill shift) visibly registers before the press.
- **Tactile press (micro signal, `1–4 f`):** Scale pointer to **`88%`** for `2 f` down, `2 f` release (`4 f` / `133 ms` total). Trigger the UI active state on frame 1 of press plus a single subtle expanding click ring (low opacity, decaying over `~10 f` secondary follow-through—no bounce).
- **Cursor during typing & end hold:** Hold the cursor stationary slightly clear of text during typing (`Beats 3 & 5`), and fade/drift it gently away from the `BRK-408` row on modal dismiss (`465–475`) so the final hold is spotless.

#### 2. Camera zoom, eye-trace & motion blur (fixing unreadable phone labels)
- **One persistent canvas, zero stop-and-fade cuts:** Track eye-trace continuously along one path: *Search Bar → filtered `BRK-408` row → `Adjust Stock` → Modal `Qty` → `Save` → `BRK-408` (`22`) + toast*. No white/black dips or opposing reversals.
- **Weight & curve (heavier than cursor):** Camera moves run **`24–30 f`** (`0.80–1.00 s`) using smooth damped ease-in-out / ease-out (`cubic-bezier(0.32, 0, 0.2, 1)` on pushes/pans; strong ease-out on pull-back) so travel feels operator-guided rather than whipped.
- **Safe margin framing:** Never crop controls tight to frame edges—leave generous padding around the active input, row label, or modal (aim for ~15–20% outer breathing room). In Beat 7, position/anchor the confirmation toast near the `BRK-408` row so both fit together inside `1.70×`. *(For 9:16 or 4:5 vertical social placements, render a dedicated crop from the 4K source instead of shrinking a 16:9 clip.)*
- **Motion blur posture:** Keep blur **off (`0°`)** on all holds, typing, and small labels so inventory text stays crisp; use **off to light (`0°–90°` shutter equivalent)** on the `24–30 f` camera pans/pushes only if stepping appears at `30 fps`.

#### 3. Typing (replacing 6 s real-time typing + typo)
- **Synthetic/speed-ramped replacement:** Cut the typo and real-time delay completely; snap typed characters onto exact integer frames while the caret stays solid during updates:
  - **`'BRK-408'`** (`7` chars, `3 f/char` = **`21 f` / `0.70 s`**, ~8.5× faster): `B` (`f108`), `R` (`f111`), `K` (`f114`), `-` (`f117`), `4` (`f120`), `0` (`f123`), `8` (`f126`).
  - **`'22'`** (replacing selected `'14'`, `4 f/char` = **`8 f` / `0.27 s`**): first `'2'` replaces the highlighted `'14'` on `f368`; second `'2'` lands on `f372`. Hold `'14'` highlighted for `18 f` (`0.60 s`) before `f368` so viewers register the "before" value. *(If Kestrel requires double-clicking to select `'14'`, trigger a crisp highlight on click press or show an explicit select-all badge rather than double-tap wobble.)*
- **No competing motion:** Camera and cursor stay locked during both typing bursts.

#### 4. Holds, transitions & pacing (fixing the 0.3 s cutoff)
- **Opening orientation (`1.50 s`):** Full-viewport resting state on `f0` gives layout context and doubles as a clean, non-blank thumbnail/poster frame.
- **Mid-clip reading holds:** `1.50 s` after filtering `'BRK-408'`, `1.00 s` after opening the modal (`Current: 14`), `0.60 s` showing `'14'` selected, and `1.67 s` on `'22'` before clicking `Save`. Never count modal slide-ins or fades toward hold time.
- **Modal timing (medium UI weight):** `16 f` ease-out open (`f251–266`) and `14 f` ease-out close (`f465–478`); `10 f` toast entry (`f489–498`). No elastic bounce.
- **Final confirmation hold (`2.80 s` pure still / `3.70 s` Beat 7):** Completely static from `f516–599` (no pulsing badge or fading toast) so phone viewers easily read both the confirmation message and `BRK-408`'s new quantity (`22`).

---

### Safety, fallbacks & export QA
- **Flash safety & controls:** Zero strobing; single-pass highlight tint on `BRK-408` qty cell (`f492–515`) stays far below 3 flashes/sec. Add pause/stop controls wherever the 20 s clip auto-plays or loops, plus a static `prefers-reduced-motion` fallback (Beat 7 frame `f599` or a clean 4-panel step still).
- **Pre-render checks:** Confirm full-bleed persistent background across frames `0–599`, fonts/assets decoded before capturing `f0`, and every keyframe on integer frames (`frame / 30`).
- **Post-export check (on the rendered MP4, not preview):** Extract and inspect stills at `f0` (poster), `f58` (mid-push), `f100`/`f247`/`f346`/`f454` (click presses), `f128` (`BRK-408`), `f368` (`14 → 2`), `f475` (modal close/pull-back), `f492` (qty `22` update), `f550` (mid-end hold), and `f599` (final frame). Watch once muted at `1×` on an actual phone screen to confirm every label can be read aloud inside its hold.
