*Assumption: One cross-platform **1080×1920 (9:16)** export built for TikTok, Reels, Shorts, and LinkedIn vertical feeds, keeping the practical, high-trust B2B developer tone (no hype banners, rapid 1-second jump cuts, whoosh SFX, synthetic voiceover, or gimmicky loops).*

---

### 1. Reframing the 16:9 desktop UI for phone legibility

**What breaks without reframing:** A letterboxed 16:9 screen turns the 12-column log table into an unreadable strip; a naive center crop cuts off the left filter sidebar (the action) and right slide-out trace inspector (the payoff); and leaving the bottom-right webcam bubble in place drops the engineer behind feed buttons and captions.

**Pattern to use:** **Split-stack with sequential single-state zoomed crops** — show **one UI region per beat** inside the portrait proof viewport (`756×496 px`), moving deliberately with smooth ~0.25–0.35s eased pans/cuts as the action travels left → center → right:

- **Beat 1 — Noise glance → count (`0–3s`):** Brief ~0.8s texture glimpse of the red/error log wall (just long enough to register chaos, not to read rows), then snap into a tight crop of the `40,000` count and top 2–3 dense rows.
- **Beat 2 — Click 1 (`3–12s`):** Crop tightly onto the **left filter sidebar** around `[filter 1: exact control label]`. Add a subtle cursor highlight ring only during the click (retain the natural click sound if captured). Cut/pan right to the **zoomed log counter + 2–3 key columns only** (hide/crop out the other 9–10 columns) showing the drop to `[count after Click 1]`.
- **Beat 3 — Click 2 (`12–21s`):** Pan back to the **left filter sidebar** around `[filter 2: exact control label]`, let the click register, then cut to the narrowed checkout service rows (still 2–3 readable columns, never all 12).
- **Beat 4 — Payoff (`21–35s`):** Pan/cut to the **right slide-out trace inspector**, cropping out the sidebar and table so the inspector fills the proof viewport and displays the failing checkout service header plus `[proof shot: exact root-cause/trace line]` at legible phone size. *(If trace text is dense, temporarily collapse the top presenter/count strip during this beat so the inspector expands vertically to `756×728 px`.)*

**Handling the bottom-right webcam bubble:** Remove it from the 16:9 UI layer completely. Relocate it into a small `208×208 px` rounded crop in the upper safe band **only if** native bubble resolution stays crisp without blurry upscaling. If it pixelates, drop the webcam entirely and let the engineer's voice carry the proof (re-shoot a quick vertical face clip only if on-camera presence is essential).

**Resolution check:** If the original 16:9 capture was recorded at 100% browser scale and zoomed text looks soft inside `756 px` width, re-record just this 35-second flow at **150–200% browser zoom** (same real data, steady cursor) rather than shipping muddy upscaled pixels. Fill the canvas behind/outside the UI crop with a muted solid or softly blurred matte matching CinderQuery's theme — not harsh black letterbox bars.

---

### 2. The 0–3 second opening (and sound-off test)

Give all three channels distinct, non-redundant jobs — zero logo bumper, zero silent lead-in, zero greeting:

- **Visual frame 1 (0.0–3.0s):** Immediate motion on the wall of **40,000 noisy error logs** scrolling/populating, tightening onto the `40,000` count badge and top error rows while the cursor moves straight toward the left filter sidebar. Keep real diegetic UI sound (mouse click/tap) cleanly in the mix.
- **Spoken hook (0.0–3.0s, natural cadence, 13 words):**
  - *If the original recording already starts cleanly on this premise, trim forward to that exact line.* If it starts with a greeting or mid-thought bridge, record one fresh human take (not synthetic VO):
  - **Draft:** *"Forty thousand error logs—watch how fast we isolate the broken checkout service."*
- **Complementary on-screen hook (4 words, no verbatim repeat):**
  - **`40,000 errors. Two clicks.`**
  - High-contrast light text inside a dark translucent backing pill (no giant all-caps clickbait banner), placed in the upper-middle safe band (`y = 288–404 px`).
  - *Why it works:* the spoken line delivers the stakes and destination (*isolate the broken checkout service*); the text delivers the scannable constraint (*40,000 errors / two clicks*) without echoing the spoken sentence word for word.

**2-second sound-off test:**
1. *Workflow visible muted?* Yes — error rows + count + moving cursor signal log triage immediately.
2. *Contrast/stakes clear in <0.5s?* Yes — `40,000 errors. Two clicks.` paired against dense noisy rows explains the clip instantly.
3. *Readable inside safe zones?* Yes — backing pill sits clear of top tabs and right-side icons.
- *Pre-flight fix:* If the first frame reads like generic spreadsheet text when muted, lead directly on the zoomed `40,000` counter beside 2–3 dense error rows instead of flashing the full 12-column grid.

---

### 3. Exact placement relative to mobile feed overlays (1080×1920)

Use cross-platform safe margins so one export survives TikTok, Reels, Shorts, and LinkedIn vertical feeds:

| Zone | Coordinates (`x` / `y`) | Clearance | What sits there |
|---|---|---|---|
| **Top chrome (blocked)** | `y = 0–288 px` (top 15%) | Keep clear | Feed tabs, search, status bar |
| **Bottom chrome (blocked)** | `y = 1248–1920 px` (bottom 35%) | Keep clear | Handle, expandable caption, audio bar, scrubber |
| **Left edge (blocked)** | `x = 0–108 px` (left 10%) | Keep clear | Curved phone-edge margin |
| **Right icons (blocked)** | `x = 864–1080 px` (right 20%) | Keep clear | Like, comment, bookmark, share icons *(where the old webcam bubble would be buried)* |
| **Safe content box** | `x = 108–864 px`, `y = 288–1248 px` | **756 × 960 px** | All text, presenter, counters, and UI proof |

Inside the `756 × 960 px` safe box (zero overlap; every vertical band sums to `1920 px`):

```text
0–288 px     [ TOP 15% — CLEAR FOR PLATFORM TABS / STATUS ]
             ┌──────────────────────────────────────┐
288–404 px   │ HOOK PILL (0–3s): "40,000 errors.    │  x: 108–864 (756 px)
             │ Two clicks." → step pill "Click 1/2" │
404–424 px   │ (20 px gap)                          │
424–632 px   │ [CAM 208×208]  [LIVE COUNT MIRROR]   │  cam: x 108–316
             │  head/eyes     "40,000 → [n] → 1"    │  gap: 20 px
             │  (omit if blurry)                    │  badge: x 336–864 (528 px)
632–656 px   │ (24 px gap)                          │
656–1152 px  │ ZOOMED SINGLE-STATE UI VIEWPORT      │  756 × 496 px (~1.52:1)
             │ Beat 1: Count + 2–3 noisy rows       │  (expands to 424–1152 px
             │ Beat 2–3: Sidebar clicks → narrowed  │   if cam/count hides on
             │ Beat 4: Right trace inspector        │   dense trace beat)
1152–1248 px │ Buffer / single-line caption seat    │  96 px clear above overlay
             └──────────────────────────────────────┘
1248–1920 px [ BOTTOM 35% — CLEAR FOR HANDLE, CAPTIONS, SCRUBBER ]
              (x: 0–108 left clear | x: 864–1080 right icons clear)
```

- **Live count mirror rule:** Populate intermediate values strictly from the real screen recording (`40,000` → `[count after Click 1]` → `1` failing checkout service) — do not invent step counts.
- **Caption handoff:** Reserve `y = 1152–1248 px` as the ceiling for any dynamic single-line captions (keep detailed `.srt`/`.vtt` CPS pacing and SDH cues to a separate captioning step, not inside hook overlays).

---

### 4. What to cut from the 2-minute walkthrough

Keep this clip strictly to **one idea**: 40,000 noisy logs → single failing checkout service in two clicks (**35 seconds**, ~75–90 spoken words at natural pace, reserving room for two visible clicks and redraws).

**Cut explicitly:**
- **Opening warm-up:** Logo splash, greeting, product intro, and overview of unrelated tabs or dashboards before the 40,000 error logs appear.
- **Pre-click wandering:** Navigating from home/login, switching workspaces, hovering menus not clicked, or slow cursor detours.
- **Extra features (spin into separate shorts):** Saved views, alerts, sharing links, query syntax tutorials, dashboards, or exports — crowding them in dilutes the two-click proof.
- **Dead air and verbal clutter:** Load spinners longer than ~0.3–0.4s (trim smoothly without hiding that the query ran), repeated explanations, filler words, and mid-thought entry bridges (*"So once you..."* — trim forward to the first self-contained sentence; never splice syllables to fabricate speech).
- **Promo tail:** Plan/pricing pitches, feature recaps, and verbal sign-offs.

**Honesty check:** If "two clicks" depends on a prerequisite shown earlier in the 2-minute video (e.g., an already-selected time window or pre-indexed service tags), do not silently hide that condition — add a concise label (`[caveat: e.g. pre-filtered window]`) or briefly name it so the claim stays accurate.

**35-second beat map:**
- `0–3s` — Opening triad (~13 words): 40,000-error visual + spoken stakes + `40,000 errors. Two clicks.`
- `3–12s` — Click 1 (~20 words): left sidebar `[filter 1]` → zoomed count drops to `[count after Click 1]`
- `12–21s` — Click 2 (~20 words): left sidebar `[filter 2]` → zoomed table isolates checkout service rows (2–3 columns)
- `21–34.5s` — Payoff (~25–30 words): right slide-out trace inspector zoomed to `[proof shot: exact failing trace/error line]`
- `34.5–35.0s` — Clean settle + hard cut

---

### 5. How to end cleanly

- **Hard payoff ending, no outro bloat:** Cut "thanks for watching," "follow for more," "link in bio," and any animated logo end card — closing cues trigger early swipe-offs.
- **Final frame (`34.5–35.0s`):** Hold squarely inside the zoomed **right slide-out trace inspector** showing the isolated failing checkout service and `[proof shot: root-cause line]`. Leave **~0.3–0.5s** after the final spoken syllable so the result registers, then cut cleanly.
- **Skip a loop:** Circular phrasing loops feel gimmicky on B2B observability demos; a crisp, confident landing on real proof performs better.
- **Where the CTA lives:** Put any trial link, docs URL, or next-step ask in the **post caption/description** outside the video timeline.
