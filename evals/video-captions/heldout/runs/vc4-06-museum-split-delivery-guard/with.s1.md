**No — do not export one video file with bouncy 42 px burned-in captions.** Your creative lead is chasing the right goals (fast single-pass production, strong social energy, consistent voice, and motion safety), and you can still keep **one single source of truth** — you just need to branch into **three surface-specific exports** at the end.

Four hard blockers break the single-file plan:

1. **CSS `prefers-reduced-motion` cannot stop burned-in MP4 motion.** That media query only controls HTML/DOM overlays (player UI, animated chrome, or DOM-rendered cue transitions). Once bouncy captions are baked into video pixels, OS reduced-motion settings do nothing — visitors with vestibular sensitivity still see full bounce.
2. **42 px falls short of comfortable daylight signage math at 16 ft.** On a 75-inch 16:9 monitor (`H ≈ 36.8 in`, `D = 192 in`, `5.2× H`), 42 px at 1080p yields **~17.9 arcmin** — barely above the 15-arcmin bare floor and below the **20–28.6 arcmin** comfortable glanceable range under atrium glare. If exported at 4K (3840×2160), 42 px halves to **~9.0 arcmin** (illegible).
3. **Burned-in captions compromise the accessibility archive.** Visitors cannot toggle, resize, restyle, search, or read them via screen readers, and you lose the ability to fix typos or translate in plain text without re-rendering video.
4. **16:9 captions collide with 9:16 social chrome.** Framing a 16:9 caption bar into vertical feeds either shrinks text unreadably, clips left/right edges, or drops it behind bottom descriptions and the right engagement rail.

*Assumptions stated:* general adult audience (plus passing lobby visitors), English reading-speed baselines, 1080p base pixel specs (with 4K equivalents called out for the 75-inch screen), and a 24–30 fps master timeline (confirm exact fps before cut-snapping).

---

### Pacing check & one concrete illustrative example

Check actual pacing math before cutting any dialogue. A **90-second explainer** narrated at **140–160 WPM** runs roughly **210–240 words (~1,260–1,440 characters including spaces)**, averaging **~14–16 CPS** — inside comfortable technical/ambient ceilings without rewriting the script. Tighten filler words or extend `out_time` by `0.2–0.5 s` into trailing silence only on cues that spike past budget, and never drop negations, units, or safety standards.

**Illustrative cue (`4.5 s` duration: `00:00:42.000 --> 00:00:46.500`):**
Line 1 (`39 chars`): `Outside totality, never look at the Sun`
Line 2 (`28 chars`): `without ISO 12312-2 glasses.`
*(Total: 67 chars newline-excluded / 68 chars newline-included → **14.9 / 15.1 CPS**; breaks cleanly before `without`, preserves exact negation and `ISO 12312-2` standard.)*

- **75" Atrium (open caption, or silent signage card):**
  - *If audio plays or toggles:* same 2-line static cue on a high-opacity matte plate at **59–67 px (1080p) / 118–134 px (4K)** — **14.9–15.1 CPS**.
  - *If strictly audio-free:* switch to a **1-fact-per-card graphic** rather than speech subtitles — header `SAFETY · OUTSIDE TOTALITY` + body **`DO NOT look at the Sun without ISO 12312-2 glasses.`** (condition-first rule, headline not echoed verbatim, generous static hold).
- **Website Accessibility Archive (closed `.vtt` sidecar):**
  ```vtt
  WEBVTT

  00:00:42.000 --> 00:00:46.500
  Outside totality, never look at the Sun
  without ISO 12312-2 glasses.
  ```
- **9:16 Social Teaser (open burned-in sentence cues, 30 fps / 67 ms gap):**
  - Cue 1 (`00:00:42.000 --> 00:00:44.500`, `2.50 s`): `Outside totality,` (`17`) / `never look at the Sun` (`21`) → 38 excl / 39 incl = **15.2 / 15.6 CPS** (bottom-heavy, comma break, 21 CPL max).
  - Cue 2 (`00:00:44.567 --> 00:00:46.500`, `1.93 s`): `without ISO 12312-2 glasses.` (`28`) → **14.5 CPS** (single line, 28 CPL max).
  *(If using punchy 1–3 word cards at 72–96 px instead, keep each beat **≥ 0.83 s** and **≤ 16 CPL**, and stack `ISO 12312-2` + `glasses.` rather than splitting or flashing words faster than ~0.8 s.)*

---

### Concrete per-surface specs

| Spec | (1) 75" Lobby Atrium (16:9, 16 ft, bright daylight) | (2) Public Website Archive (16:9) | (3) Vertical Social Teasers (9:16, 1080×1920) |
|---|---|---|---|
| **Caption mode** | **Open burned-in** only if the signage player strips sidecars (else styled closed `.vtt`). For **strictly audio-free** screens, use **1-fact-per-card graphic signage**. | **Closed sidecar `.vtt`** (`<track kind="captions" srclang="en" label="English" default>`) + downloadable `.srt` & **plain-text transcript**. No burned-in duplicate text. | **Open burned-in** (feeds strip sidecars, autoplay muted). Turn off platform auto-CC so text does not double up. |
| **Reading speed (CPS)** | **14–17 CPS** (~130–160 WPM); leave **0.5–1.0 CPS headroom** so passersby joining mid-sentence can read cleanly. | **13–16 CPS** for dense technical/educational content (general adult ceiling **17–20 CPS**); leave **0.5–1.0 CPS headroom**. | **17–20 CPS** ceiling (**14–17 CPS** on safety rules/numbers); **≥ 0.83–1.0 s** min beat duration. |
| **Line width & count** | **32–42 CPL**, max **2 lines** (target ~32–39 CPL at 67 px so text stays inside 70–80% width). | **37–42 CPL**, max **2 lines**; break at punctuation/clauses, keep articles, prepositions, negations, names & units intact. | *Sentence:* **18–28 CPL** (max 2 lines). *Punchy 1–3 word:* **10–16 CPL** (single line preferred). |
| **Type size & face** | **59–67 px at 1080p** (**118–134 px at 4K**), bold/semibold (`600–700`), high x-height sans-serif (distinct `I`/`l`/`1`/`0`/`O`), line-height `1.2–1.3`. | **42–56 px equivalent at 1080p** (~4–5% of frame height), user-resizable in player/OS, line-height `1.2–1.3`. | *Sentence:* **48–68 px**. *Punchy 1–3 word:* **72–96 px**, bold/extrabold (`600–800`), optional key-word color accent. |
| **Safe clearance** | **10–13% bottom** (~108–140 px at 1080p / 216–280 px at 4K) for bezels & sightlines; **5–10% top & sides**. | **8–10% bottom** (up to **~130 px** at 1080p) above scrubber/hover UI; **5–10% top & sides**; 70–80% max width. | **Top ~15%** (~288 px), **Bottom ~30–35%** (~576–672 px), **Left ~10%** (~108 px), **Right ~16–20%** (~173–195 px). Safe box: **x = 120–888 px** (~768 px wide), **y = 288–1248 px** (~960 px tall). Anchor at **y = 1000–1210 px** (52–63% down). |
| **Glare & contrast** | Matte high-opacity plate (`rgba(15, 20, 28, 0.85)` to `rgba(0, 0, 0, 0.90)`, **≥ 0.82–0.90 alpha**), `#FFFFFF`/`#F8FAFC` text (**≥ 4.5:1**, easily **7:1+** over solar corona). Pad `~0.18em 0.45em`, radius `4–8 px`. | Default semi-opaque plate (`rgba(15, 20, 28, 0.78)` to `rgba(0, 0, 0, 0.82)`), `#FFFFFF`/`#F8FAFC` text (**≥ 4.5:1** floor, **7:1** comfortable on small screens). | Semi-opaque plate (`rgba(15, 20, 28, 0.78–0.82)`) **or** heavy dark outline (`2–4 px` at 1080p equiv.) + soft shadow (`0 2px 10px rgba(0,0,0,0.65)`). Stress-test over the brightest corona/flare frame. |
| **Motion limit** | **Static per cue** — calm non-flashing fades or hard cuts only. Zero bounce, pulse, or karaoke (`< 3 Hz`). | **Static cues by default.** `prefers-reduced-motion: reduce` turns off any optional DOM/UI fade transitions (never needed to rescue baked-in pixels). | **Beat-synced cuts or subtle active-word highlight/weight shift** — calm, non-flashing (**< 3 Hz**), no continuous bounce or strobe (social apps cannot strip baked-in motion). |
| **Coexistence & special notes** | Lift compact lower thirds ~24–32 px above the caption band; use top-safe (`8–10%`) only if a bottom graphic is locked. | **SDH:** unlabeled established solo speaker; `- ` dashes for dual speakers; explicit `NAME (off-screen):` / `[Name, off-screen]` (never italics alone); concise `[source/action]` sound cues (`[crowd gasps]`), skipping visually obvious noises. Provide **audio description** or voiced explanation for visual-only diagrams. | **Organic vs. paid ads:** paid in-feed ads add a CTA card below organic chrome and need slightly taller bottom clearance than organic posts. Keep text clear of mouths, chins, hands, and props; visually center when lines fit left of the icon rail. |

#### 75-inch lobby monitor distance math (`H ≈ 36.77 in`, `W ≈ 65.37 in`, `D = 16 ft = 192 in`)
Using `cap = 2 × D × tan(θ/2)`, `em = cap / 0.70`, `em_px = (em / H) × 1080`:

| Visual angle | Cap height | Font `em` | Size at 1080p | Size at 4K (2160p) | Legibility verdict |
|---|---|---|---|---|---|
| 15 arcmin | 0.84 in | 1.20 in | ~35 px | ~70 px | Bare floor (do not use under glare) |
| *Lead's 42 px* | *1.00 in (1080p)* | *1.43 in (1080p)* | *42 px (~17.9 arcmin)* | *42 px (~9.0 arcmin)* | *Tight at 1080p; illegible at 4K* |
| 20 arcmin | 1.12 in | 1.60 in | ~47 px | ~94 px | Bottom of comfortable signage band |
| 25 arcmin | 1.40 in | 2.00 in | ~59 px | ~117 px | Comfortable mid-range target |
| 28.6 arcmin | 1.60 in | 2.28 in | **~67 px** | **~134 px** | Classic `1 in / 10 ft` daylight target |

---

### Single-source workflow

Keep **one master edit** and **one canonical caption file**, then generate the three outputs from preset templates:

1. **Master one clean, textless video (16:9).** Frame critical eclipse diagrams and subjects with center-weighted margin so a 9:16 crop stays clean. Verify narration speaks every visual-only fact (phase names, eye-safety rules, timestamps) — otherwise plan a separate audio-described track for the archive.
2. **Author one canonical timed-text master (`.vtt` + `.srt` export).**
   - Snap cues to shot boundaries (`cut - 2 frames` out; `cut` onset when speech starts within ~1–6 frames after a cut; ~2-frame inter-cue gap: ~67 ms at 30 fps / ~83 ms at 24 fps).
   - Verify syntax before branching: `.vtt` starts with `WEBVTT`, uses **dot (`.`)** milliseconds, and escapes literal `<`, `>`, `&` as `&lt;`, `&gt;`, `&amp;`; `.srt` has no header, sequential numbering, and uses **comma (`,`)** milliseconds.
   - Check SDH labels, consistent numeral formatting (`ISO 12312-2`, degrees, percentages), duration (`0.83–1.0 s` min to `6.0–7.0 s` max), and exact CPS/CPL headroom.
3. **Export three surface deliverables from those two assets:**
   - **Atrium:** 16:9 clean master + scaled **59–67 px (1080p) / 118–134 px (4K)** static matte-plate captions (burned-in only if the CMS drops sidecars; plus a separate graphic-card loop if any screen is permanently silent).
   - **Website Archive:** 16:9 clean master (no burned-in captions) + canonical **`.vtt` SDH sidecar** + downloadable `.srt` & plain-text **transcript** + CSS `prefers-reduced-motion` guard for player UI/DOM overlays only.
   - **Social Teasers:** 9:16 reframe (1080×1920) + open captions built from the canonical timecodes, clamped to `x = 120–888 px / y = 288–1248 px`, styled in your energetic 48–68 px sentence or 72–96 px 1–3 word template with restrained non-flashing motion (`< 3 Hz`), verified against organic vs. paid-ad bottom chrome.
4. **Update once, ship cleanly.** Any typo, date, or wording edit happens once in the canonical text source: the website archive updates immediately in plain text with zero video re-render, and only burned-in surfaces re-export from their preset.

*Decision to confirm before final export:* verify whether the atrium CMS can render styled sidecar `.vtt` tracks (avoiding burned-in atrium renders altogether) and whether any lobby display runs strictly muted so we know if a 1-fact-per-card safety loop is needed.
