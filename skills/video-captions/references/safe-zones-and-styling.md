# Safe zones, contrast, and visual styling

Platform overlays vary slightly across app versions and phone aspect ratios, so treat the margins below as conservative **universal starting safe zones** that keep text clear across major feeds without clipping.

## Universal safe-zone starting margins

### Vertical portrait video (1080×1920)

Social feed apps draw account chrome at the top, engagement icons along the right edge, and caption/description/audio bars across the bottom third.

| Edge | Starting clearance (% of frame) | Starting clearance (at 1080×1920) | What sits there |
|---|---|---|---|
| Top | ~15% | ~288 px | Status bar, app header, search/tabs, back button |
| Bottom | ~30–35% | ~576–672 px | Creator handle, description text, hashtags, audio pill, progress scrubber |
| Left | ~10% | ~108 px | Rounded phone corners and safe edge breathing room |
| Right | ~16–20% (about a sixth) | ~173–195 px | Like, comment, share, save, and profile buttons |

- **Usable safe box (conservative cross-post):** roughly **x = 120 px to 888 px** (width ~768 px, roughly seven-tenths of frame width) and **y = 288 px to 1248 px** (height ~960 px, half of frame height).
- **Default caption anchor on vertical portrait:** lower-middle of the *safe box* (roughly **52–63% down the full frame**, around y = 1000–1210 px), centered slightly left of center if the right button rail is heavy — or shifted **above** a speaker's hands/props and **below** their mouth/chin.
- **Single-platform & ad-chrome adjustments:** if the video targets only one app and the team tests against its current overlay template, organic bottom clearance can sometimes ease toward roughly a quarter of the height. Conversely, **paid in-feed ads** add an extra call-to-action button/card below organic chrome and typically need slightly taller bottom clearance than organic posts — distinguish the two when writing a CSS spec or layout guide.

### Landscape video (16:9 — 1920×1080)

Classic broadcast title-safe margins keep captions inside the inner 80–90% of the frame, clear of rounded players, scrubbers, and edge cropping.

| Edge | Starting clearance (% of frame) | Starting clearance (at 1920×1080) | What sits there |
|---|---|---|---|
| Top | ~5–10% | ~54–108 px | Player title bar, chapter badge, channel bug |
| Bottom | ~8–10% (up to ~130 px) | ~86–130 px | Player scrubber bar, hover controls, timeline preview |
| Left / Right | ~5–10% | ~96–192 px | Edge crop safety and breathing margin |

- **Default caption anchor on 16:9:** centered roughly a tenth above the bottom edge (above the scrubber bar), staying within roughly **70–80% max width** so lines break cleanly into two balanced rows.

### Square (1:1 — 1080×1080) and 4:5 (1080×1350)

- Keep ~8–10% margins on sides and top, and roughly a sixth at the bottom so mobile feed controls and player bars do not touch the baseline.

## Legibility and contrast recipes

Captions travel across bright skies, white slides, dark shadows, and noisy foliage inside a single clip. Target **at least 4.5:1 effective contrast** against the worst-case frame behind the text (7:1 is comfortable for small captions on mobile).

Choose one clean legibility treatment:

1. **Semi-opaque backing plate (strongest default for accessibility & mixed footage):**
   - White or off-white text (`#FFFFFF` or `#F8FAFC`) on a dark translucent rectangle (`rgba(15, 20, 28, 0.78)` to `rgba(0, 0, 0, 0.82)`).
   - Padding: ~`0.18em 0.45em` (or ~6–10 px vertical, 12–18 px horizontal at 1080p) with subtle rounded corners (`4–8 px`).
   - Use either one solid box per cue or tight line-hugging boxes (`box-decoration-break: clone` in CSS).
2. **Heavy stroke + soft drop shadow (clean open social look):**
   - Bold/semibold sans-serif weight (`600–800`), never thin/light weights.
   - Crisp dark outline (`~2–4 px` at 1080p, or CSS `-webkit-text-stroke` / layered `text-shadow` ring) plus a soft dark ambient shadow (`0 2px 10px rgba(0,0,0,0.65)`).
   - Still test over solid pure-white frames; if letters lose crispness, add a subtle translucent plate behind them.
3. **Avoid:** bare white text with a tiny 1 px blur, thin/light font weights, pure neon accents over busy video, and low-opacity gray text.

## Type sizing starting ranges

Scale text proportionally to frame height so it stays readable on a held phone screen:

- **16:9 (1920×1080, laptop/desktop/living-room):** ~42–56 px body captions (~4–5% of frame height), line-height ~1.2–1.3. Avoid dipping under ~36 px on 1080p video.
- **Vertical portrait (1080×1920):** ~48–68 px for standard sentence captions (~2.5–3.5% of height), or ~72–96 px for short 1–3 word punchy emphasis captions — always constrained inside the 768 px safe width.
- **Font choice:** plain, high x-height geometric or humanist sans-serif with distinct `I`, `l`, `1`, and `0`/`O` shapes. Avoid condensed display or script faces for subtitles.

## Viewing distance and large-screen / ambient displays

Lobby TVs, clinic/museum signage, trade-show displays, and wall kiosks are viewed **much farther from the screen** than a laptop or living-room sofa (often 4–6× picture height rather than 2.5–3×), usually muted and under overhead glare. Do not reuse desktop 42 px defaults blindly.

- **Distance-scaled sizing formula (starting rule of thumb):** compute cap height from viewing distance `D` via visual angle (`cap ≈ 2 × D × tan(θ/2)`), then divide by roughly `0.70` to approximate font `em` size (`em_px ≈ (em_in / screen_height_in) × 1080` at 1080p).
  - Bare minimum legibility: **~15 arcmin** (`~0.5 in` cap height per `10 ft`, or ~`0.42%` of distance).
  - Comfortable glanceable signage/captions: **~20–28.6 arcmin** (`~0.7–1.0 in` cap height per `10 ft`, or ~`0.6%–0.85%` of distance — the classic `1 in` per `10 ft` signage guideline).
  - *Worked example (invented):* a **55-inch 16:9 wall display** (`H ≈ 27.0 in`) viewed from **12 ft** (`144 in`, `5.3× H`) yields ~`0.63 in` cap / `36 px` at 15 arcmin (floor), ~`0.84–1.05 in` cap / `48–60 px` at 20–25 arcmin, and ~`1.20 in` cap / `69 px` at 28.6 arcmin (strong starting target when viewers glance up across glare or walk past).
- **Glanceable ambient pacing:** viewers join mid-sentence from across a room, so prefer **~14–17 CPS (~130–160 WPM)**, shorter lines (**~32–42 CPL**), clean bottom margin (**~10–13%** to clear bezels, media bars, and seated sightlines), a solid or high-opacity matte backing plate (`>= 0.82–0.90` alpha) to fight room reflections, and **calm non-flashing fades or hard cuts** (zero bouncing or pulsing text).
- **Multi-surface single-source workflow:** keep **one clean textless master MP4** and **one canonical timed-text source** (`.vtt`/`.srt`), then generate surface-specific outputs: burned-in open exports only for feeds or standalone signage players that drop sidecar tracks, and toggleable closed sidecar tracks for web players, video hosts, and LMS/docs embeds. Note that CSS `prefers-reduced-motion` affects only DOM/HTML overlays, never pixels baked into an MP4.

## Coexisting with lower thirds, faces, and UI

- **Never cover mouths, eyes, or key hands/props.** If framing puts the speaker's chin near the bottom band, lift captions briefly to a top-safe position rather than masking lip reading.
- **Lower-third collision rule:** viewers expect dialogue captions near the bottom of a landscape frame, so avoid jumping them to the top edge unless the bottom lane is genuinely blocked. While a lower third (name + title card) is visible, prefer:
  1. **Keep captions anchored low; lift the lower third cleanly:** place the 2-line caption band in its normal lower title-safe lane (above the player scrubber) and position a compact lower-third card cleanly above it on the left (clear gap of at least ~24–32 px, and never touching the speaker's chin/face); or
  2. **Lift captions to top-safe only as the fallback:** when a broadcaster/brand template locks the lower third into the bottom band, or the subject's mouth sits low in frame, shift captions temporarily to the top-safe band (WebVTT `line:8%` or top ~8–10%) for those cues only.
- **Product/code screen recordings:** if essential code or UI labels fill the bottom edge, keep captions at top-safe or toggleable sidecar mode rather than stamping burned-in text over the UI the viewer came to read.

## HTML layout and safe-zone preview sheets

When asked to deliver a self-contained HTML caption layout or safe-zone sheet (especially for screenshot review at **1280×800**):

- Fit the **entire visual comparison or frame sheet cleanly inside 1280×800** using an explicit vertical flex/grid column budget (for example, compact header `~54 px`, 2-up video frames `~340–380 px`, spec strip `~170–210 px`, concise footer `~36 px`, with `>= 12 px` gaps and zero overlapping status pills, spec rows, or clipped edges).
- For vertical portrait comparisons, render scaled phone frames side-by-side (for example, height ~560–640 px, width ~315–360 px) so both bad/unsafe overlays and corrected safe-zone captions are readable in one glance.
- Paint realistic mock video backdrops (sky/bright highlight zone + busy mid-tone shapes + dark area, or mock speaker silhouette with head/chin marked) so contrast treatment is visibly stress-tested — not flat solid gray rectangles. Inspect inline SVG polygon layers carefully so no stray seam, gap, or clipping artifact cuts behind caption plates.
- Keep **status badges and coordinate callout labels in non-overlapping lanes**: never drop an overflow pill badge on top of a safe-zone coordinate label, and ensure the broken "Collision" frame places its unbacked caption across a **bright highlight region** as well as the colliding graphic so both contrast washout and placement collision are immediately visible.
- **Visual centering inside asymmetric rails:** keep short captions visually centered on the canvas when width fits cleanly to the left of the right-hand icon rail; shift subtly left only when a wide line would actually graze the icons.
- **When the brief asks for high-energy 1–3 word social captions:** match the brief's tempo and confidence rather than defaulting to static subtitle boxes — use strong display scale (keeping it inside the safe width), crisp entry/exit timing synced to speech beats or musical cadence, subtle emphasis color or weight shift on the active word/phrase, and clear separation from products, hands, and faces. Include a clean safe-zone check (noting organic vs. paid-ad bottom bars when relevant) while keeping motion non-flashing (< 3 Hz).
- **Drop-in CSS hygiene for caption overlays:** verify recommended properties do not conflict (for example, avoid pairing `text-wrap: balance` with `white-space: nowrap` or inline box backgrounds that break across tight single-word spans), keep selectors copy-ready, and rank audit findings by severity before presenting the fix.
- **Hierarchy with display titles:** when a headline or hook title shares the frame with captions, size the headline clearly larger than supporting captions so visual priority reads instantly.
- Mark platform UI overlay zones with **subtle, restrained guides** (thin dashed safe-box outlines or very light translucent edge masks and concise unobtrusive labels) rather than heavy opaque stripes, keeping the mockup clean and letting the caption contrast and placement lead.
- Anchor every callout label and leader line directly onto the exact guide line, margin edge, or caption element it measures — never leave arrows floating vaguely nearby — and leave generous outer padding inside 1280×800 so nothing feels cramped.
- For "avoid vs. fix" comparisons, make the failure frame honestly show real collisions (e.g., caption colliding with both bottom description text and right-edge action icons, or low contrast over a bright patch) right beside the clean safe-zone fix.
- Keep surrounding chrome quiet and high-contrast so the viewer's eye lands immediately on the caption legibility, safe-zone clearance, and lower-third separation.
