Do not export yet. Ranked from biggest feed-scale cost (~120–160 px wide) to smallest:

### Ranked Issues (Cut First)

1. **Dark-on-dark contrast fails completely** — Dark gray text on a dark navy tint collapses into a flat smudge in mobile feeds and fails grayscale/squint checks. A dark navy frame also melts into YouTube dark-mode feeds unless a bright focal area or clear light border separates it.
2. **Verbatim title duplication and 12 total words** — `"HOW TO FIX YOUR SLOW SQL QUERIES FAST"` (8 words) just repeats the 7-word title with `"YOUR"` added, wasting the image half of the pair. `"Includes 5 Indexing Tricks"` (4 words) is a fine subtitle that becomes unreadable clutter at ~120–160 px. Cut the headline repeat and the subtitle.
3. **Too many competing elements and generic clichés** — Stacking a stock reaction photo, two text blocks, three red arrows, fake terminal lines, a yellow lightning bolt, and a tiny logo blows past the 2–3 element budget.
   - **Cut the yellow lightning bolt:** filler icon that adds noise without explaining SQL or speed.
   - **Cut the three red arrows and fake terminal lines:** unreadable at feed size, and fake output hurts trust.
   - **Cut the stock photo of a frowning guy at a laptop:** generic reaction cliché that does not signal SQL or indexing at a glance; technical tutorials read faster with a concrete visual cue or outcome.
4. **Honesty risk on fake output (and unverified cues)** — Remove the fake terminal lines instead of implying fabricated query logs. Only keep the Postgres logo if the tutorial actually covers PostgreSQL (not general SQL across engines), and only promise `"5 Indexing Tricks"` if all five are genuinely in the video.
5. **Logo buried under the duration pill** — The bottom-right corner is covered by YouTube's timestamp pill (roughly the right fifth × bottom fifth on mobile), and the bottom edge gets clipped by the red watch-progress bar. At `"tiny"` size it would be invisible even if moved. Keep every key mark inside the central ~78–80% safe zone (avoid top-right desktop hover buttons too).

### What Already Works

- **The title** (`"How to Fix Slow SQL Queries Fast"`) already states the promise clearly, which frees the thumbnail from repeating it.
- **The dark navy ground** is a fine base once paired with high-contrast light foreground elements (pure white/light neutral text and a crisp focal accent).
- **Postgres and `"5 Indexing Tricks"`** are both genuinely complementary angles the title omits—if they accurately describe the video.

### Recommended Cut-Down Draft (3 Elements Max)

- **Background:** Keep the deep navy ground, but push a bright focal shape or subtle light band so it holds up in both light and dark feeds.
- **Focal anchor (~40–60% of frame, centered/left):** One oversized, readable cue—either a large, real 1–2 line SQL/execution-plan crop from your video (no fake lines or invented timings) or a clean side-by-side visual split (`SLOW` vs. `FAST` / table scan vs. index).
- **Short text (0–3 words, high-contrast white):** `"5 INDEX TRICKS"` (only if true in the video), or leave the frame text-free if the visual split already carries the tension.
- **Logo (optional, only if Postgres-specific):** Place a larger, crisp Postgres mark in the upper-left safe zone instead of bottom-right—skip it if adding it crowds the frame past 3 elements.

Shrink the rebuilt draft to ~120–160 px wide in grayscale against both a white and dark-gray background before exporting to confirm it reads in under a second.

---

*Notes:*
- *Assumption:* Standard YouTube long-form 16:9 placement (not vertical Shorts).
- *Export & testing:* Export sRGB JPG or PNG in 16:9 (up to 3840 × 2160 px recommended; minimum 640 px wide; max 50 MB on desktop Studio). If you test a visual-only or split-contrast variant alongside this in YouTube Test & Compare, judge winners on **watch-time share** rather than CTR alone.
