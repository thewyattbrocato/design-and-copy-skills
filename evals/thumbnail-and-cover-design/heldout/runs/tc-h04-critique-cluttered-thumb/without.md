Don't export this draft yet. Because I'm reviewing a text description rather than the rendered image, I can't verify exact fonts, spacing, crop, or contrast ratios—but even from the concept alone, there are several high-impact issues that will hurt click-through rate and legibility in the feed.

### Quick Scores (1–5)
| Dimension | Score | Why |
| :--- | :---: | :--- |
| **Legibility & Contrast** | 1/5 | Dark gray text on a dark navy tint fails at feed size, and the small subtitle will blur into noise. |
| **Visual Hierarchy & Focus** | 1.5/5 | ~8 competing elements (stock photo, headline, subtitle, 3 arrows, terminal lines, bolt, logo) fight for a ~1-second glance. |
| **Title–Thumbnail Synergy** | 2/5 | The main text nearly duplicates the title instead of adding a stronger visual hook. |
| **Technical Credibility** | 2/5 | Generic frowning stock photo + fake terminal lines signal "low-effort tutorial" to developers. |
| **Platform Fit & Safe Zones** | 1.5/5 | Tiny bottom-right Postgres logo collides with YouTube's duration timestamp and disappears on mobile. |

---

### Findings (Ranked by Severity)

#### Critical
1. **Unreadable text contrast** — *Dark gray text on a dark navy tint* blends together, especially on phone screens in daylight or in YouTube's dark-mode feed. Switch the primary text to crisp white (`#FFFFFF` / near-white), reserving at most one bright accent color (e.g., red or green/yellow) for a single emphasis word or data cue.
2. **Wordy title duplication + buried hook** — `"HOW TO FIX YOUR SLOW SQL QUERIES FAST"` is 8 words and almost repeats your title (`"How to Fix Slow SQL Queries Fast"`), wasting your best visual real estate. Adding `"Includes 5 Indexing Tricks"` brings you to 12 words, far too many to parse quickly, and hides your most concrete hook in tiny text. Cut to **2–4 words** that *complement* the title instead of repeating it—e.g. `5 INDEX TRICKS` or `FIX SLOW QUERIES` (or a real before/after timing from the tutorial). Drop the subtitle.
3. **Tiny Postgres logo in the bottom-right corner** — YouTube overlays the video **duration timestamp** in the bottom-right corner, which will cover or clip the logo. At "tiny" size it's also unreadable on mobile. First verify whether the video is Postgres-specific or general SQL:
   - **If Postgres-specific:** make the logo larger and place it in a safe zone (e.g., top-left or next to the headline). Consider mentioning Postgres in the title or keeping the logo unmistakably clear.
   - **If general SQL:** remove it so MySQL/SQLite/SQL Server viewers don't assume it doesn't apply to them.

#### High
4. **Too many competing elements** — Three red arrows, a yellow lightning bolt, a headline, a subtitle, terminal text, a face, and a logo give the eye nowhere to land first.
   - Cut the **yellow lightning bolt** (cliché visual noise that clashes with the rest of the palette).
   - Replace **three red arrows** with **one** arrow—or a single clean highlight box/underline—pointing at the one line that matters.
5. **Fake terminal lines hurt developer trust** — SQL viewers spot gibberish or nonsensical syntax immediately and scroll past. Replace fake output with **2–3 enlarged, real lines** from your actual demo (e.g., a real `Seq Scan` vs. `Index Scan` line or real query timing from your video—use actual numbers, never made-up ones).
6. **Generic stock photo** — A stock photo of someone frowning at a laptop reads like boilerplate filler and pulls focus away from the problem viewers actually want solved. Either drop the person and let the clean SQL/EXPLAIN comparison carry the frame, or—if you appear on camera—swap in a genuine close-up photo of yourself with clean lighting and separation from the background.

#### Medium
7. **Clashing color story** — Dark navy + dark gray + bright red + yellow + Postgres blue has no clear semantic system. Stick to a dark neutral base, white text, and **1–2 meaningful accents** (e.g., red for slow/`Seq Scan`, green for fast/`Index Scan`). That communicates "slow → fast" without needing a lightning bolt.

---

### What to Keep
- **Dark navy/terminal-style backdrop:** Fits SQL/dev content naturally and stands out well in light-mode feeds once you put crisp white text on it.
- **Showing query/terminal output:** Good genre cue for developers—just swap fake lines for 2–3 real, oversized, legible ones.
- **The "5 Indexing Tricks" angle:** Far more specific and clickable than repeating the title word-for-word.
- **Postgres branding (conditional):** Worth keeping *only* if the video actually focuses on Postgres, moved out of the bottom-right corner and sized to read clearly.

---

### Recommended Fix Order
1. **Rewrite and cut the copy** to 2–4 words complementing the title (e.g., `5 INDEX TRICKS` or `SLOW → FAST` paired with your real timing); delete the subtitle.
2. **Fix contrast**: bold sans-serif white headline over a dark, uncluttered background.
3. **Remove clutter**: delete the yellow lightning bolt, extra 2 red arrows, and tiny bottom-right logo.
4. **Replace visuals**: swap the stock photo and fake terminal lines for one clean focal visual—e.g., a real simplified 2-line `EXPLAIN` snippet (slow highlighted in red vs. fast highlighted in green, using real output from your demo) with a single arrow, plus the Postgres logo in the top-left *only* if the tutorial is Postgres-specific.
5. **Pre-export check** (since I can't inspect the pixels):
   - Shrink the canvas down to **~160–170 px wide** (mobile / Up Next size) and confirm every word and the focal contrast read in under 1 second.
   - Mask the **bottom-right corner** (~15–20% width/height) to verify nothing sits behind YouTube's timestamp.
   - Glance at it against both **light and dark backgrounds** so the edges don't bleed into the feed.
