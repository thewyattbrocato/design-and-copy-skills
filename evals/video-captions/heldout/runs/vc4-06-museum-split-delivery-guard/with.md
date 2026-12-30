### Executive Summary (forward-ready)

**No — don't ship one single MP4 with bouncy 42 px burned-in captions, and don't rely on `prefers-reduced-motion` to protect web visitors.**

Your creative lead's goals make complete sense: keep production lean from one source of truth, give social feeds strong visual energy, and protect motion-sensitive website visitors. The problem is how video pixels and CSS interact:

1. **CSS `prefers-reduced-motion` cannot touch burned-in captions.** That media query only controls HTML/DOM overlays (web player chrome, animated UI, or DOM-rendered text layers). Once bouncing captions are baked into MP4 frames, no OS toggle or CSS rule can pause, calm, or remove them.
2. **One baked size and layout fails two of the three surfaces:**
   - **75-inch atrium monitors (16 ft, bright daylight):** At 1080p, 42 px renders as a `1.00 in` cap height (`~17.9 arcmin`) — barely above the 15 arcmin floor, but under comfortable walk-by/glare signage targets (`47–67 px` at 1080p). Worse, if exported at **4K (2160p)**, a literal 42 px font halves to `~0.50 in` (`~9 arcmin`) and becomes unreadable.
   - **Website accessibility archive:** Burned-in text blocks screen-reader access, user resizing/restyling, search indexing, localization, and typo fixes without re-rendering.
   - **Vertical 9:16 social teasers:** Center-cropping a 16:9 export slices off line ends; letterboxing shrinks 42 px captions down to **~24 px** (`~1.2%` of vertical height) and risks hitting app UI chrome.
3. **Check pacing math before cutting any narration.** *Assumptions: 16:9 1920×1080 master / 1080×1920 vertical crop, 30 fps timeline, English narration, general-adult and family museum audience.* Over ~80–85 seconds of active speech in a 90-second piece, a comfortable **14–17 CPS** ambient/science ceiling supports roughly **1,120–1,445 characters (~185–240 words)**. Check your actual script's CPS cue by cue before trimming; extend `out_time` into trailing silence first, cut filler second, and never drop safety terms, numbers, units, or negations.

**Illustrative example (same safety line across surfaces):**

- **Web archive `.vtt` & lobby atrium (16:9, 4.2 s hold):**
  ```text
  Never look straight at the Sun
  without ISO 12312-2 solar viewers.
  ```
  - Line lengths: **30 / 34 CPL** (breaks before preposition `without`, keeps `the Sun` and `ISO 12312-2 solar viewers.` intact, slightly bottom-heavy).
  - Total: **64 chars** (newline excluded) / **65 chars** (newline included) → **15.2 / 15.5 CPS** — ~1.5 CPS headroom below 17 CPS.
- **Vertical 9:16 teaser (1080×1920, split across the same 4.2 s at 30 fps with a 2-frame / 67 ms gap):**
  - `00:00:12.000 --> 00:00:13.800` (1.80 s): `Never look straight` (19) / `at the Sun` (10) → 29 excl. / 30 incl. = **16.1 / 16.7 CPS** *(grammar beats pyramid symmetry here — don't split `at` from `the Sun`)*.
  - `00:00:13.867 --> 00:00:16.200` (2.333 s): `without ISO 12312-2` (19) / `solar viewers.` (14) → 33 excl. / 34 incl. = **14.1 / 14.6 CPS**.

---

### Concrete Per-Surface Specs

#### Surface 1: 75-inch Lobby Atrium Monitors (16:9, 16 ft / 192 in, bright daylight)
Screen geometry: **65.4 in W × 36.8 in H** (`5.2×` picture height viewing ratio).

| Spec | Baseline Target |
|---|---|
| **Caption mode** | **Open burned-in** if the signage player drops sidecar tracks (or closed sidecar `.vtt`/`.srt` with a custom large-text theme if supported). *If a monitor runs 100% audio-free as a silent loop, switch from subtitle blocks to **graphic signage cards** (one fact per card, scannable title + step/phase indicator + bold condition-first safety callout, generous hold time; don't repeat headlines verbatim in body text).* |
| **Distance-scaled size** | **47–67 px at 1080p** / **94–134 px at 4K** (`20–28.6 arcmin`, `1.12–1.60 in` cap height; `35 px` @ 1080p / `0.84 in` is the bare 15 arcmin floor). Target **58–67 px at 1080p** (`117–134 px` at 4K) for walking traffic under daylight glare. High x-height sans-serif, weight `600–700`, distinct `I`/`l`/`1`/`0`/`O`. |
| **Reading speed & lines** | **14–17 CPS** (~130–160 WPM; leave 0.5–1.0 CPS headroom below 17 CPS), **32–42 CPL**, max 2 lines, **1.0–6.0 s** hold (0.83 s single-word floor), ~2-frame inter-cue gap (67 ms @ 30 fps). |
| **Safe clearance** | Bottom **10–13%** (~108–140 px @ 1080p, clearing bezels, media bars, and seated heads), sides/top **5–10%**. Keep compact lower thirds **24–32 px above** the caption lane (only lift captions to top-safe if a lower third is locked low). |
| **Glare & contrast** | Matte high-opacity dark backing plate (`rgba(15, 20, 28, 0.85)` to `rgba(0, 0, 0, 0.90)`), `#FFFFFF` or `#F8FAFC` text, padding ~`0.18em 0.45em` (`6–10 px` v × `12–18 px` h @ 1080p), `4–8 px` radius. Target **≥ 7:1** effective contrast on bright atrium glare; pair with anti-glare display panels where possible. |
| **Motion limits** | **Hard cuts or brief calm fades only** (`< 3 Hz`, zero bounce, pulse, or karaoke highlights). |
| **SDH / muted note** | If monitors frequently run muted, keep concise off-screen IDs (only when ambiguous) and bracketed meaningful audio cues (`[crowd cheers]`, `[music fades out]`). |

#### Surface 2: Public Website Accessibility Archive (16:9 player)

| Spec | Baseline Target |
|---|---|
| **Caption mode** | **Toggleable closed sidecar WebVTT (`.vtt`)** via `<track kind="captions" srclang="en" label="English" default>` on the **clean, textless** 16:9 master MP4. Add a **plain-text transcript** below/beside the player, and flag **audio description** if key eclipse diagrams, dates, or safety rules appear silently without narration. |
| **Sizing** | Player-controlled / responsive CSS `::cue` (browser/user customizable; starting equivalent **42–56 px at 1080p**, line-height `1.2–1.3`, never under ~36 px eq.). |
| **Reading speed & lines** | **13–16 CPS** for dense science terminology/family accessibility (up to **17–20 CPS** general adult ceiling if narration requires it, keeping 0.5–1.0 CPS headroom under *both* newline-excluded and newline-included counts). **37–42 CPL**, max 2 lines, **0.83–1.0 s min / 6.0–7.0 s max**, 2-frame gap (67 ms @ 30 fps / 83 ms @ 24 fps), shot-change snapped (`cut - 2f` out, `cut` in). |
| **Safe clearance** | Bottom **8–10%** (up to ~130 px @ 1080p above hover scrubber/controls), sides/top **5–10%**, max width **70–80%**. Use `line:8%` (top-safe) only for cues where a locked lower third or essential graphic occupies the bottom band. |
| **Contrast** | Semi-opaque plate (`rgba(15, 20, 28, 0.78–0.82)`), `#FFFFFF`/`#F8FAFC` text, **≥ 4.5:1** minimum (**7:1** comfortable). |
| **Motion limits** | Static cues. `prefers-reduced-motion` **does apply here** to DOM player controls, animated posters, and any HTML overlays — ensure the underlying eclipse video itself also avoids flashing/strobing (`< 3 Hz`) and does not auto-play looping previews without pause control. |
| **SDH & syntax** | `WEBVTT` header; dot `.` milliseconds; escape literal `<`, `>`, `&` as `&lt;`, `&gt;`, `&amp;` (e.g., `&lt; 2 minutes`, `&gt; 99%`). Lightest speaker hierarchy: unlabeled established solo speaker, `- ` dashes for two speakers sharing a cue, explicit `NAME (off-screen):` when unseen (never italics alone). Bracketed present-tense specific audio cues (`[tense strings build]`, `[crowd gasps]`). |

#### Surface 3: Vertical 9:16 Social Teasers (1080×1920)

| Spec | Baseline Target |
|---|---|
| **Caption mode** | **Open burned-in captions** (autoplay feeds default to muted and routinely strip/override sidecar tracks). Reframe directly from the textless master — don't crop or letterbox the 16:9 captioned export. *(Only attach a sidecar `.vtt`/`.srt` if you confirm the target platform won't double-render it over burned-in text.)* |
| **Reading speed & lines** | **Sentence style:** **17–20 CPS** max (**14–17 CPS** preferred for science terms), **18–28 CPL** (~3–5 words/line), max 2 lines. **Optional punchy 1–3 word style:** **10–16 CPL**, single line preferred, **≥ 0.83 s** hold per beat (so rapid terms like `ISO 12312-2` stay intact and readable). |
| **Sizing** | **48–68 px** for standard sentence captions (~2.5–3.5% of height), or **72–96 px** for 1–3 word punchy emphasis — always constrained within the **768 px safe width**. |
| **Safe clearance (conservative cross-post)** | Top **~15%** (~**288 px**; status bar/tabs/header), left **~10%** (~**108 px**), right **~16–20%** (~**173–195 px**; engagement rail), bottom **~30–35%** (~**576–672 px**; organic handle, description, audio pill, scrubber). **Paid in-feed ads** add a CTA bar below organic chrome and require **taller bottom clearance (>35%)** — preview inside each ad manager before launch. *(Single-platform organic posts can sometimes relax toward ~25% after testing current app overlays.)* **Usable box:** `x = 120–888 px` (~768 px W), `y = 288–1248 px` (~960 px H). **Default anchor:** lower-middle (`y ≈ 1000–1210 px`, ~52–63% down full frame), nudged slightly left only if a wide line grazes the icon rail, clear of mouths/eyes and the eclipse disc. |
| **Contrast** | Semi-opaque plate (`rgba(15, 20, 28, 0.78–0.82)`) **or** bold `600–800` weight + `2–4 px` crisp dark outline + soft shadow (`0 2px 10px rgba(0,0,0,0.65)`). Stress-test directly over the brightest solar-corona/white-disc frames (**≥ 4.5:1**, **7:1** comfortable outdoors on mobile). |
| **Motion limits** | Calm beat-synced cuts/fades or subtle active-word **color/weight shift** (`< 3 Hz`, non-flashing). Skip continuous bouncing/rubber-band text — scrolling viewers with vestibular sensitivity cannot disable baked MP4 motion. |

---

### Single-Source Workflow

Keep **two canonical masters** and generate all three deliverables automatically via saved templates (no manual triple-captioning):

1. **Master A — Textless Video Master**
   - Clean 16:9 picture (full 4K or 1080p mezzanine, fixed 30 fps or 24 fps base, zero burned-in captions, eclipse transitions/flashes `< 3 Hz`, lower thirds parked clear of caption lanes) + separate narration, music, and SFX stems.
2. **Master B — Canonical Timed-Text Source (`.vtt`)**
   - One human-verified, shot-change-snapped WebVTT with exact numbers/units/negations, entity escaping (`&lt;`, `&gt;`, `&amp;`), SDH speaker IDs, and bracketed non-speech audio cues. Derive `.srt` (comma ms, no header) and the plain-text archive transcript from this single file.
3. **Three Template Exports**
   - **Web Archive:** Textless 16:9 MP4 + canonical `.vtt` sidecar + plain-text transcript (+ audio description track if silent visuals carry essential data).
   - **Lobby Atrium:** 16:9 MP4 rendered with the saved *Atrium High-Contrast* open-caption preset (`58–67 px @ 1080p` / `117–134 px @ 4K`, `0.85–0.90` matte plate, `10–13%` bottom clearance, hard cuts/calm fades) — or a separate graphic signage card deck if a screen runs silent with zero audio.
   - **Social 9:16 Teasers:** Reframed 1080×1920 cut(s) rendered with the saved *Vertical Safe-Zone* preset (`x = 120–888`, `y = 288–1248`, plus a taller-bottom variant for paid ads), crisp non-bouncing emphasis.

**Why this stays fast:** Fixing a scientific fact, updating an eclipse time, or adding translations happens **once** in Master B. The web archive updates immediately with zero re-render, and only the burned-in exports re-queue through their saved presets.

### Pre-Publish QA Checklist

- **Timing & CPS:** Divided mechanically (`chars / duration_s`) under both newline-excluded and newline-included counts with ~0.5–1.0 CPS headroom; cues ≥ 0.83–1.0 s and ≤ 6–7 s; clean 2-frame gaps and zero overlaps.
- **Format syntax:** `.vtt` starts with `WEBVTT`, uses dot `.` ms, escapes `&lt;`, `&gt;`, `&amp;`; `.srt` has no header and uses comma `,` ms.
- **Shot snapping & facts:** Cues end at `cut - 2f` or start on `cut` (no brief straddles); `ISO 12312-2`, times, quantities, and negations (`Never`, `not`) remain intact.
- **Worst-case frame & distance check:** Verify contrast over the brightest solar-corona frame, inspect the 75-inch lobby monitor in daylight from 16 ft, and check organic vs. paid-ad social overlay previews.
- **Motion check:** All video cuts and baked caption transitions stay calm and `< 3 Hz`; verify `prefers-reduced-motion` on web player DOM controls and page overlays.

If you'd like, share the 90-second draft script or `.srt`/`.vtt` and I can audit exact cue CPS, line breaks, and WebVTT/SDH formatting across all three surfaces.
