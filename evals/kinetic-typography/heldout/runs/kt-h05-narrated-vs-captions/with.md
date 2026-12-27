*Assumptions: adult audience, Latin script, 16×9 desktop/web product walkthrough (with possible 1×1 or 9×16 social cutdowns), sound may be off.*

---

### Evaluation of the Producer's Direction

The proposed direction will hurt comprehension and make the product harder to see rather than keeping viewers hooked. Ranked defects:

1. **Verbatim duplication and split attention (Critical):** Putting the entire voiceover in giant center-screen text *and* burning standard subtitles at the bottom forces viewers to read the same words in two conflicting styles while trying to listen and follow a UI walkthrough. That creates split attention, visual fatigue, and worse recall.
2. **Product UI obstruction (Critical):** Huge bold center-screen text covers the very interface a product walkthrough is meant to show.
3. **Stacked motion and missing reading holds (High):** Word-by-word pop-ins + bounce + color highlights stack multiple competing motion cues. At normal narration pace (~150–160 WPM, ~2.5 words/sec), continuous popping leaves no clean reading hold, approaches the 3 flashes/sec comfort ceiling, and fails motion-sensitive viewers.
4. **Unnecessarily burned-in subtitles (Medium):** Hard-coded subtitles cannot be toggled off, resized, or styled by viewers, and they lock the video to one aspect ratio—risking collisions with 16×9 player scrub bars or 9×16 platform chrome.
5. **Contrast and legibility risk over UI (Medium):** Product interfaces are frequently bright or busy; bare bold text or unbacked captions will fail contrast as screens change.

---

### Revised On-Screen Text Plan (45-Second Narrated Walkthrough)

Split the work into **two non-competing tracks** so each does one job well:

#### 1. Speech Captions (Verbatim Meaning — Calm Track)
* **Delivery:** Provide a toggleable closed-caption track (**WebVTT/SRT**) wherever the player supports it. Burn captions in *only* for channels that lack CC support.
* **Placement:** Pinned in a consistent lower safe zone—in 16×9, clear the bottom ~8–10% player scrub bar (keep inside ~10–20% from bottom, ~5–10% side margins). Never bounce or shift positions mid-sentence.
* **Pacing & Line Caps:** Max **2 lines** per cue (~37–42 chars/line in 16×9), broken at natural phrase boundaries. Target **≤ 15–17 CPS** (~150–170 WPM) on clean hold (below the 17–20 CPS adult ceiling because viewers are also tracking a UI), with a **≥ 0.83 s** minimum hold and **≤ 7.0 s** maximum single-cue hold.
* **Legibility:** Semi-opaque dark backing plate (75–90% opacity) with crisp light text, weight `500–600`, maintaining **≥ 4.5:1** contrast against the brightest UI frame.

#### 2. Kinetic Display Titles & Callouts (Structure & Emphasis — Sparse Track)
* **Role:** Reserve the center frame for the product UI. Use **5 brief structural beats** (hook, 3 key moments, closing CTA/URL) with generous UI-only stretches between them—never more than **one focal text zone at a time** (plus the calm caption lane).
* **Copy:** 2–5 words per beat, summarizing the takeaway rather than transcribing filler words. Together, the 5 beats should make the walkthrough understandable even if watched 100% muted with captions off.
* **Motion:** Whole-block or line-by-line (60–120 ms stagger)—**no** word-by-word popping, bounce, or stacked color flashes. Animate 1–2 compositor-friendly properties only: a short vertical slide (`8–24 px`) + opacity fade, or a padded mask wipe (line-height ≥ 1.2 with vertical cushion so descenders `g, y, p, j` never clip).
* **Contrast:** Full solid backdrop card for opening hook and closing end card; localized directional scrim or opaque pill plate (**≥ 3:1** for large display type, **≥ 4.5:1** for smaller labels) for over-UI callouts placed in quiet negative space (e.g., upper-left safe band).

---

### Sample 45-Second Timeline & Hold Budget

Reading speed is budgeted on **clean hold only** (`total = enter + clean_hold + exit`), targeting **~10–15 CPS** for display titles over motion and **~8–12 CPS** (plus extra buffer) for the closing URL:

| Timecode | Beat / Screen Zone | Example Copy (Length) | Enter / Clean Hold / Exit | Clean-Hold Speed |
|---|---|---|---|---|
| `0:00.00–0:03.50` | **Hook Card** (solid backdrop) | `"Cut review time in half"` (23 chars, 5 words) | `0.30 s` / `2.95 s` / `0.25 s` | 7.8 CPS / 102 WPM |
| `0:03.50–0:11.00` | **UI Demo 1** (unobstructed UI + captions) | *No display text* | — | — |
| `0:11.00–0:14.20` | **Callout 1** (quiet top/side safe band) | `"1. Auto-assign reviewers"` (24 chars, 3 words) | `0.25 s` / `2.75 s` / `0.20 s` | 8.7 CPS / 65 WPM |
| `0:14.20–0:23.00` | **UI Demo 2** (unobstructed UI + captions) | *No display text* | — | — |
| `0:23.00–0:26.20` | **Callout 2** (quiet top/side safe band) | `"2. Catch blockers in 1 click"` (28 chars, 5 words) | `0.25 s` / `2.75 s` / `0.20 s` | 10.2 CPS / 109 WPM |
| `0:26.20–0:36.50` | **UI Demo 3** (unobstructed UI + captions) | *No display text* | — | — |
| `0:36.50–0:39.70` | **Callout 3** (quiet top/side safe band) | `"Zero status-chasing"` (19 chars, 2 words) | `0.25 s` / `2.75 s` / `0.20 s` | 6.9 CPS / 44 WPM |
| `0:39.80–0:45.00` | **End Card / CTA** (solid backdrop, `0.10 s` breath) | `"Try it free at acme.example"` (27 chars, 5 words) | `0.30 s` / `4.90 s` / `0.00 s` | 5.5 CPS / 61 WPM |

*(If the producer wants to keep the energy high, pace the **visual UI cuts and voiceover** tightly rather than bouncing the typography.)*

---

### Cross-Format & Pre-Export Sign-Off Checks

* **9×16 / 1×1 cutdowns:** Do not scale down the 16×9 export. Remap text into vertical safe margins (**~14–19% top**, **~24–32% bottom**, **~16–20% right rail**), raise relative type size for phone viewing, and shorten lines (~18–28 chars for titles, ~24–32 for captions).
* **Reduced motion & web embeds:** If any title layer is rendered in HTML/CSS, honor `prefers-reduced-motion: reduce` (static or brief calm fade, same hold timing) and keep the full phrase intact for screen readers.
* **Deliverables:** Export a clean **poster/still frame** (complete hook or end card, never a blank `t=0` or half-masked frame) and pair the video with a full **text transcript**.
* **Final audit:** Watch once **muted** at phone width (~360–390 pt), scrub to the brightest UI frame behind every text block to verify contrast, and confirm zero clipped descenders or overlapping UI chrome.
