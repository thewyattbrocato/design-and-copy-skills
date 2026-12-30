### Executive summary — **No, don't ship one baked-in file**

Your creative lead's core goal—**author once and keep messaging consistent without bloated rework**—is right, and a single-source pipeline achieves it. Exporting **one** MP4 with bouncy 42 px burned-in captions does not:

- **`prefers-reduced-motion` cannot affect baked-in video pixels.** That CSS media query only governs HTML/DOM overlays (site UI and custom WebVTT styling). Bouncy captions rendered into an MP4 bounce for *every* visitor regardless of OS settings—creating a vestibular hazard on your public **accessibility archive**.
- **Burned-in text fails archive accessibility.** Web visitors need toggleable closed sidecar captions (`.vtt`) so they can resize, restyle, read via assistive tech, search, translate, and fix typos in plain text without re-rendering video.
- **42 px is borderline for daylight atrium viewing (and breaks if exported at 4K).** A 75-inch 16:9 screen (`H ≈ 36.8 in`, `W ≈ 65.4 in`) viewed from **16 ft** (`192 in`, **5.2× picture height**) puts 42 px at **1080p** at **~1.00 in cap height (~17.9 arcmin)**—above the bare 15 arcmin legibility floor (35 px), **but below the comfortable 20–28.6 arcmin glanceable signage range (47–67 px)** needed in bright daylight glare. If exported at 4K (2160p), 42 px drops to **~9.0 arcmin (~0.50 in cap)**—illegible.
- **16:9 burned-in captions break on 9:16 social feeds.** Shrunk letterboxed clips lose readability, cropped edges cut off text, and bottom-lane 16:9 captions collide with app handles, descriptions, and right-edge buttons.
- **Bouncing text competes with science diagrams and safety rules.** On a calm 90-second eclipse explainer, continuous bounce/karaoke distracts from eclipse visuals and critical eye-safety warnings.

*Assumptions: general adult audience, English, 30 fps timeline (1 frame ≈ 33 ms; 2-frame gap ≈ 67 ms), 1920×1080 base for landscape pixel math (double pixel sizes for 4K/3840×2160), 1080×1920 for vertical.*

---

### Per-surface production specs

| Spec | (1) 75″ Lobby Atrium Monitors (16:9, 16 ft, bright daylight) | (2) Public Website Accessibility Archive (16:9) | (3) Vertical Social Teasers (9:16, 1080×1920) |
|---|---|---|---|
| **Caption mode** | **Burned-in open** (most signage players drop sidecars; serves both unmuted & muted units). *If a screen runs purely silent with zero audio*, switch to **1-fact-per-card graphic signage** (title + step/phase + condition-first rule; never repeat the headline verbatim in body text). | **Closed sidecar WebVTT** (`<track kind="captions" srclang="en" label="English" default>`) + **plain-text transcript** on the page. Add an **audio description** track (or spoken explanation) for visual-only eclipse diagrams/charts. | **Burned-in open** (feeds autoplay muted and ignore sidecars). Also attach the `.vtt`/`.srt` sidecar on platforms that accept it (e.g., YouTube Shorts, LinkedIn). |
| **Type size & font** | **59–67 px at 1080p** (25–28.6 arcmin; **~1.40–1.60 in** cap height; **47 px / 20 arcmin** lower comfort bound; **118–134 px at 4K**). Bold geometric/humanist sans-serif with high x-height and clear `I/l/1`, `0/O`. | **User/player-controlled**; default CSS styling ~42–56 px equivalent at 1080p (~4–5% height), `line-height: 1.2–1.3`, never under ~36 px scaled. | **48–68 px** (`~2.5–3.5%` of 1920 px) for standard sentence captions; **72–96 px** only for short 1–3 word hook cuts. Weight `600–800`, high x-height sans-serif. |
| **Reading speed & timing** | **14–17 CPS** (~130–160 WPM) so walk-by viewers joining mid-loop can read easily. Min `0.83–1.0 s`, max `6.0–7.0 s`, ~2-frame (67 ms) gap. | **13–16 CPS** for dense science/safety terms (**17–20 CPS** general adult); leave **0.5–1.0 CPS headroom** below any strict cap so both newline-excluded and newline-included counts pass. Snap cuts (`cut − 2f` end or cut onset). | **17–20 CPS** general; pull down to **14–16 CPS** on safety rules and standards (e.g., `ISO 12312-2`). Min `0.83–1.0 s`, max `6.0–7.0 s`, ~2-frame gap. |
| **Line width & count** | **32–40 CPL**, max 2 lines (keeps 59–67 px inside ~75–80% width). Linguistic breaks only; keep numbers with units and standard IDs intact. | **37–42 CPL**, max 2 lines. Balanced or slightly bottom-heavy grammatical breaks. | **18–28 CPL** (~3–5 words/line), max 2 lines for sentence captions (or **10–16 CPL**, single line preferred, for 1–3 word emphasis). |
| **Safe zones & clearance** | **Bottom 10–13%** (~108–140 px @ 1080p) to clear bezels, media bars, and seated sightlines; **top/sides 5–10%**. Keep graphics separate from captions. | **Top 5–10%** (54–108 px), **bottom 8–10%** (~86–130 px, clear of scrubber), **left/right 5–10%** (96–192 px), max width ~70–80%. While a lower third appears, keep captions low and lift the compact lower third ≥ 24–32 px above; only shift captions to top-safe (`line:8%`) if the bottom lane is locked or covers a chin. | **Conservative cross-post safe box:** top **~15%** (288 px), bottom **~30–35%** (576–672 px, **organic**—reserve extra bottom room for **paid in-feed ads** with CTA cards; single-platform organic tests can ease toward ~25%), left **~10%** (108 px), right **~16–20%** (173–195 px). Usable box: **`x = 120–888 px` (~768 px wide), `y = 288–1248 px` (~960 px tall)**. Anchor **`y ≈ 1000–1210 px`** (~52–63% down), centered unless wide lines graze the right rail. |
| **Glare & contrast** | **High-opacity matte backing plate** (`rgba(15, 20, 28, 0.85–0.90)` or solid `#0F141C`), `#FFFFFF`/`#F8FAFC` text, padding `0.18em 0.45em`, `4–8 px` radius. Exceed 4.5:1 to overcome bright atrium reflections. | **Semi-opaque plate** (`rgba(15, 20, 28, 0.78)`–`rgba(0, 0, 0, 0.82)`), `#FFFFFF`/`#F8FAFC` text, **≥ 4.5:1** contrast (aim for **7:1** on small sizes). | Same semi-opaque plate **or** `2–4 px` dark outline + soft shadow (`0 2px 10px rgba(0,0,0,0.65)`). Stress-test over bright solar/corona frames (target ≥ 4.5:1; 7:1 comfortable on phones). |
| **Motion limits** | **Hard cuts or calm fades only.** Zero bounce, pulse, scrolling, or flashing (< 3 Hz). | **Static cues by default.** `prefers-reduced-motion: reduce` applies cleanly here to suppress optional DOM/UI fade transitions. | **No continuous bounce, rainbow karaoke, or flashing (< 3 Hz).** If using teaser emphasis, limit to calm cuts or subtle static weight/color highlight on the active phrase. |
| **SDH / non-speech audio** | Add concise bracketed tags only when unmuted/mixed audio carries essential cues (`[crowd cheers at totality]`), or omit audio cues entirely on strictly silent signage cards. | **Full SDH:** established visible solo host unlabeled; `- ` dashes for two speakers in one cue; explicit `NAME (off-screen):` / `[Name, off-screen]` (never italics alone) for VO; specific bracketed sounds (`[warm synth swells]`, `[music stops abruptly]`), no obvious visual noises, no spoilers. | Include speaker/sound context only if essential to understand a muted teaser beat. |

---

### Concrete pacing check & cross-surface example

Suppose the narrator warns about eclipse eye safety from `00:00:42.000` to `00:00:46.000` (**4.0 s**):

- **Raw verbatim draft (check math first):**
  `Never look directly at the partial sun` (38 chars) / `without ISO 12312-2 eclipse viewers.` (36 chars) → **74 chars** excl. newline (**75** incl.) ÷ 4.0 s = **18.5 CPS** (**18.8 CPS** incl.). Too fast for both technical/safety readability (13–16 CPS) and glanceable lobby viewing (14–17 CPS).
- **Tightened canonical WebVTT / Lobby line** (drops only redundant `"directly"` and already-shown `"eclipse"`; keeps negation `"Never"`, condition `"partial sun"`, and standard `"ISO 12312-2"` intact; **note:** if a legal/verbatim policy forbids tightening, extend trailing hold or split across shots instead):
  ```text
  00:00:42.000 --> 00:00:46.000
  Never look at the partial sun
  without ISO 12312-2 viewers.
  ```
  - Line lengths: **29** / **28** chars (clean grammatical break before `without`, never splitting `ISO 12312-2`).
  - Reading speed: **57 chars** excl. (**58** incl.) ÷ 4.0 s = **14.3 CPS** excl. (**14.5 CPS** incl.) — passes **16 CPS** technical and **17 CPS** lobby targets with **≥ 1.5 CPS headroom**.
  - *Escape rule:* in `.vtt`, escape any literal `<`, `>`, or `&` (e.g., `&lt; 2 min of totality`) so WebVTT does not parse `<` as a cue tag.
- **Silent lobby card variant** *(only if a lobby screen runs with zero audio)*:
  - Title: `EYE SAFETY`
  - Body (condition-first, no headline duplication, 4–6 s hold): `Outside totality: never view the sun without ISO 12312-2 viewers.`
- **Vertical 9:16 teaser split** *(30 fps, 67 ms / 2-frame gap; avoids cramped single-block wraps)*:
  - `00:00:42.000 --> 00:00:43.933` (1.933 s): `Never look` (10) / `at the partial sun` (18) → **28 chars** excl. (**29** incl.) = **14.5 CPS** (**15.0 CPS** incl.).
  - `00:00:44.000 --> 00:00:46.000` (2.000 s): `without ISO 12312-2 viewers.` (28 chars, 1 line; size ~48–50 px to clear 768 px safe width without splitting the preposition or `ISO 12312-2`) → **14.0 CPS**.

---

### Single-source workflow

Keep **two canonical masters** and render three thin outputs—never edit captions inside a baked-in MP4:

1. **Master 1 — Clean textless video + separate graphic/audio stems:** 16:9 archival master with no burned-in captions (keep lower thirds on a toggleable graphic layer and save dialogue/music/SFX separately so reframing and audio description stay easy).
2. **Master 2 — Canonical timed-text file (`eclipse.en.vtt`):** plain-text, version-controlled WebVTT with verified CPS/CPL, shot-snapped timestamps, SDH tags, and escaped `&lt;`/`&gt;`/`&amp;` entities. Export `.srt` from this single source if a social/signage tool requires `.srt` (comma millisecond separator).
3. **Derive the three deliverables:**
   - **Lobby export:** Master 1 + lobby open-caption preset (**59–67 px @ 1080p**, matte plate ≥ 0.85 alpha, calm fades/cuts) → standalone MP4 *(or swap to static signage cards for zero-audio loops)*.
   - **Website archive:** Master 1 web encode + sidecar `eclipse.en.vtt` via `<track kind="captions" srclang="en" label="English" default>` + companion plain-text transcript + audio-description check; apply CSS `prefers-reduced-motion` only to DOM transitions/overlays.
   - **Vertical 9:16 teasers:** Reframed 9:16 timeline (re-centering subjects/diagrams inside the safe box) + caption layer re-broken from Master 2 to **18–28 CPL**, anchored at `y ≈ 1000–1210 px`, calm non-flashing emphasis + sidecar upload where supported.
