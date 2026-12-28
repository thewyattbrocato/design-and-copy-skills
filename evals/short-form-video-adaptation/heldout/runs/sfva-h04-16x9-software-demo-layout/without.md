### Target Spec & Key Constraint
- **Canvas:** `1080 × 1920` (9:16), 30 or 60 fps.
- **Core rule:** Do **not** shrink the 16:9 desktop frame to fit horizontally (`1080 / 1920 = 0.56×` turns 12 px table text into ~6.8 px mush). Treat the 16:9 recording as a wide source canvas and move a tight virtual camera across **one zone at a time**.
- **Placeholder note:** Brackets like `[Click 1 filter]` and `[intermediate count]` mark the exact text shown in your recording—keep them verbatim rather than rewriting UI copy.

---

### 1. Reframing the Dense 16:9 UI for Phone Legibility

Use **zone-based cropping + snappy virtual-camera moves** (0.25–0.35s eased pans or hard match-cuts on clicks—avoid slow continuous pans, which blur monospace log text on small screens).

| Moment / UI Zone | Source Crop (from 1920×1080) | Scale to Vertical Card | Resulting Text Readability | What to Show / Hide |
|---|---|---|---|---|
| **Opening noise wall** (0–3s) | Table header/counter + top-left status & red error rows (~`850–1000 px` wide) | ~`1.0–1.15×` | Counter legible via vector pill; error rows read as red *density* | Let the 12-column texture communicate overwhelm; don't expect viewers to read every column |
| **Left filter sidebar** (Click 1) | Sidebar (~`300–360 px` wide) + adjacent left edge of table header | **`2.4–2.8×`** | 12–13 px labels → **~30–36 px** on canvas (crisp, instant tap target) | Hide columns 4–12 and the right drawer completely |
| **Table collapse** (Payoff of clicks) | Count bar + **2–4 key columns only** (e.g., `Level`, `Service`, `Message`/`Status`, ~`500–650 px` wide) | **`1.5–1.9×`** | 12–13 px rows → **~19–25 px** on canvas | Dim/blur inactive header chrome to ~30% brightness so the eye snaps straight to the shrinking count |
| **Right trace inspector** (Reveal) | Slide-out drawer only (~`450–560 px` wide) | **`1.7–2.1×`** | 12–13 px trace values → **~21–27 px** on canvas | Hide sidebar and table noise; **mask out the bottom-right webcam region** if it overlaps the drawer crop |

**Four legibility fixes that make dense observability UI work on mobile:**
1. **Use crisp vector readout pills for tiny source numbers:** If scaling a 1080p capture softens the `40,000` counter or `1` result count, overlay a sharp native-resolution badge directly beside (never falsely altering) the real UI value, echoing the exact verbatim count (`40,000 → [intermediate count] → 1`).
2. **Mitigate 1080p upscale softness:** Apply subtle sharpening (`Unsharp Mask` ~15–25%) on zoomed crops. *(For future recordings, capture at 4K or 150% browser zoom and track the webcam on a separate layer.)*
3. **Add synthetic click cues:** Desktop cursors get lost after cropping. Place a clean `48–64 px` radial **click-ripple ring** synced to the exact frames of Click 1 and Click 2 (hollow ring so the text underneath stays readable).
4. **Orient the viewer with a tiny UI breadcrumb:** Inside the top edge of the proof card, swap a 1-word label (`Sidebar` → `Logs` → `Trace`) so viewers never lose spatial context during tight crops.

---

### 2. The 0–3 Second Opening (Built for Sound-Off)

Skip intros, greetings, logo slates, and zoomed-out overviews.

- **Frame `0.0s` (visual):** Open *in motion* (`100% → 108%` subtle push-in over 0.3s) on a cropped wall of red error rows with the **`40,000` error counter** clearly enlarged/badged at the top of the UI card. Place a tiny subtle `CinderQuery` wordmark inside the card chrome so silent viewers recognize the product immediately without spending a second on a title card. Engineer bubble is already live in the lower-left (mid-focus, no wave).
- **Spoken hook (`0.0–2.8s` — 10 words, ~3.5 words/sec):**
  > *"Forty thousand errors—let's isolate what broke checkout in two clicks."*
  *(Punchier 8-word alt if your engineer speaks slower: "Forty thousand errors. One broken service. Two clicks.")*
- **Complementary on-screen headline (`0.0–3.0s`, top band):**
  - Line 1 (bold, ~68 px): **`40,000 errors → 1 service`**
  - Compact pill beside/above: **`2 CLICKS`**
  - *Why complementary, not verbatim:* The screen carries the **numerical transformation** instantly; the voice adds **narrative tension and names checkout**.
  - **Caption rule for 0–3s:** Suppress *burned-in* live word-by-word captions until `3.0s` so viewers don't bounce between two competing text blocks during the scroll decision. Rely on native platform CC for exact-word accessibility in those first 3 seconds, then switch burned-in captions on at `3.0s`.

**3-Point Sound-Off Test (run on mute before exporting):**
1. Scrub `0.0–1.0s`: Is the problem (**40,000 noisy error logs**) obvious without audio?
2. Freeze at `1.5s`: Is the promise (**isolated to 1 service in 2 clicks**) readable in under a second?
3. Play to `3.0s`: Does the cursor visibly approach Click 1 so momentum carries into beat 2?

---

### 3. Exact Placement vs. Mobile Feed Overlays (`1080 × 1920`)

These coordinates clear the **union safe zone** across TikTok, Instagram Reels, and YouTube Shorts so one master export works everywhere:
- **Top overlay danger zone:** `y = 0 – 250 px` (status bar, search, feed tabs)
- **Bottom overlay danger zone:** `y = 1440 – 1920 px` (`480 px`: handle, caption, audio ticker, scrub bar)
- **Right icon rail danger zone:** `x = 920 – 1080 px` from `y = 850 – 1680 px` (`160 px`: like, comment, bookmark, share, audio disc)
- **Left bezel margin:** `x = 0 – 56 px`

```text
  x=0      x=56                 x=320              x=900  x=920    x=1080
y=0   +---------------------------------------------------------------+
      |              TOP OVERLAY DANGER ZONE (0–250 px)               |
y=255 |   +-------------------------------------------------------+   |
      |   |  HOOK HEADLINE (0–3s) / STEP PILL (3–35s)             |   | ← x=56..1024
      |   |  e.g. "40,000 errors → 1 service"  [2 CLICKS]         |   |   (above rail)
y=405 |   +-------------------------------------------------------+   |
y=425 |   +-------------------------------------------------------+   |
      |   |  UI PROOF CARD (rounded 24 px, subtle 1 px border)    |   |
      |   |  Cropped CinderQuery panel · 968 × 615 px (~1.57:1)   |   |
      |   |                                                   +---+---|
y=850 |   |  Keep key data, counters & click rings            | R |   | ← RIGHT
      |   |  left of x=900 in lower 190 px (y=850–1040)       | A |   |   ICON
y=1040|   +---------------------------------------------------+ I |   |   RAIL
      |                                                       | L |   |
y=1110|   +------------+  +-------------------------------+   |   |   |
      |   |  PRESENTER |  |  LIVE CAPTIONS (from 3.0s)    |   | x |   |
      |   |  240×240   |  |  Left-aligned · 2 lines max   |   | ≥ |   |
      |   |  x=56..296 |  |  3–5 words · 46 px bold       |   |920|   |
y=1330|   |  (circle/  |  |  x=320..890, y=1130..1330     |   |   |   |
y=1350|   +------------+  +-------------------------------+   +---+---+
      |             90–110 px breathing gap above UI chrome           |
y=1440| - - - - - - - - - - SAFE BOTTOM LIMIT - - - - - - - - - - - - |
      |      BOTTOM OVERLAY DANGER ZONE (handle / caption / bar)      |
y=1920+---------------------------------------------------------------+
```

**Why each element sits there:**
- **Backdrop (`0–1080 × 0–1920`):** Heavily blurred (`40–60 px` Gaussian) and darkened (`20–30%` brightness) copy of the 16:9 screen (or solid matching slate) behind the rounded card—no black letterbox bars.
- **Presenter moved bottom-left (`x = 56–296`, `y = 1110–1350`):** Moving the engineer from desktop bottom-right to vertical bottom-left clears the entire platform icon rail. Keeping it at **`240 × 240 px`** is roughly `1:1` native pixels if the original webcam bubble is ~200–280 px wide, so it stays sharp without upscaling. *(If the bubble is baked into the 16:9 track and smaller than `180 px`, cap it at `200 × 200 px` or reshoot a crisp 35s phone reaction track.)* Add a thin `3 px` ring in CinderQuery's accent color.
- **Live captions (`x = 320–890`, `y = 1130–1330`):** Width of `570 px` at `46 px` bold fits ~18–22 characters/line (3–5 crisp words), high-contrast text with a dark translucent pill or `3 px` stroke, active-word highlight. Keeps `110 px` clear above the bottom overlay and `30 px` clear of the icon rail.
- **Note on `y = 850–1040` right corner of UI card:** The rounded card stays visually centered (`x = 56–1024`), while *readable values and click rings* stay inside `x = 56–900` below `y = 850` so nothing hides behind the top Like/Heart button.

---

### 4. What to Cut from the 2-Minute Walkthrough

**Cut completely (~85 seconds outside the target moment):**
- **Openers & bumpers:** Greetings (*"Hey everyone…"*), company intros, animated logo stingers, agenda previews.
- **Navigation & setup:** Login screens, workspace pickers, time-range toggles, dashboard tours before the 40,000 error rows are already visible.
- **UI chrome tours:** Walking through all 12 columns one by one, sidebar filter categories, saved views, settings, or secondary tabs unused in these two clicks.
- **Wrong turns & exploration:** Typos, clearing mistyped filters, hovering across unrelated rows before reaching the checkout service.
- **Post-payoff tangents & outros:** Follow-on deploy/code dives, Slack alerting demos, CSV exports, pricing mentions, and *"check out our docs / like and subscribe"* sign-offs.

**Tighten *inside* the 35-second moment:**
- **Mouse travel & hover pauses:** Speed-ramp (`2–3×`) or snap-cut sweeping cursor travel between the left sidebar, table count, and right trace drawer.
- **Loading spinners / re-render lag:** Trim waits longer than `~0.25s` down to 3–5 frames so the filter feels snappy without looking fabricated.
- **Verbal filler & back-references:** Cut *"um," "so as you can see," "let's go ahead and."* If the original line says *"like I showed earlier,"* trim that clause or drop in one 3-second pickup voiceover line so the clip stands 100% alone.

**Do *not* cut:**
- Keep **`0.8–1.2s` of the live row-count collapse** after Click 1 and Click 2 so viewers actually *witness* 40,000 logs disappear rather than assuming a jump-cut trick.
- Keep smooth audio continuity (tiny J-cuts/L-cuts over visual snap-cuts, optional subtle click SFX around `-20 dB`).

---

### 5. Integrated 35-Second Beat Sheet

*(If trimming dead air lands at 27–30s, ship it at 27–30s—never pad to reach 35s.)*

| Time | Beat | UI Crop & Motion | Top Band Text | Audio / Caption Rule |
|---|---|---|---|---|
| `0.0–3.0s` | **Hook** | Red error flood + `40,000` counter; subtle push-in (`100→108%`) | `40,000 errors → 1 service` + `2 CLICKS` pill | 10-word spoken hook; burned-in captions OFF |
| `3.0–6.0s` | **Stakes** | Zoomed table header/noise; cursor moving left | `THE PROBLEM` | 1 crisp line on why scrolling 12 columns fails; captions ON |
| `6.0–13.0s` | **Click 1** | `0.3s` snap-pan left to sidebar (`2.4–2.8×`); ring on `[Click 1 filter]` (~`9.0s`); `0.9s` live drop to `[intermediate count]` | `CLICK 1 OF 2` | Brief narration of Click 1; speed-ramp hover |
| `13.0–21.0s` | **Click 2** | Snap-pan to `[Click 2 filter/row]`; ring (~`16.0s`); `0.9–1.2s` live collapse down to `1` failing checkout service | `CLICK 2 OF 2` | Brief narration of Click 2; hold drop so it feels real |
| `21.0–31.0s` | **Trace reveal** | Snap-pan/cut right to trace inspector (`1.7–2.1×`); thin accent box on the failing checkout span/error line | `ROOT CAUSE` | 2 crisp sentences explaining what the failing trace shows |
| `31.0–35.0s` | **Payoff & end** | Steady hold on legible trace inspector + `40,000 → 1 · 2 clicks` badge | `40,000 → 1 · 2 clicks` | Single closing line (~2s) + `1.5s` clean hold; cut out |

---

### 6. How to End Cleanly

- **Reward the pause (`1.5–2.0s` hold):** Hold dead-steady on the zoomed right-hand trace inspector so viewers can actually read the failing `checkout` line (or screenshot/pause on it) instead of whipping away mid-reveal.
- **One crisp closing line (organic default — loop-friendly):**
  - Spoken (~2s): *"From forty thousand errors straight to checkout—two clicks."*
  - On-screen: **`40,000 → 1 · 2 clicks`** (plus a subtle `CinderQuery` mark).
  - **Hard cut immediately after the hold** with no fade-to-black and no 3–4s logo bumper—the sudden contrast jump from `1` clean trace back to the `40,000` red error flood at `0.0s` drives natural rewatches and protects completion rate.
- **Paid / lead-gen variant only:** Swap the final `2.0–2.5s` top badge to a single short action line (e.g., **`Try CinderQuery free`** or **`Full walkthrough in bio`**) strictly inside `y = 255–405 px`, keeping the proof frame visible behind it.
- **Audio tail:** End cleanly on the final consonant with `0.15–0.25s` natural room tone—no abrupt click pop and no long fading outro bed.

**Pre-export check:** Upload as an unlisted draft or preview inside each platform's real overlay template on both a standard `16:9` phone viewport and a tall `19.5:9` phone screen to confirm the `240×240` presenter ring, live captions, and Click 1/2 rings clear every button.
