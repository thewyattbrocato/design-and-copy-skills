### Evaluation of the Producer’s Direction

The producer is trying to solve two real problems—**holding attention in the first few seconds** and **making the walkthrough work on mute**—but this execution will actively hurt both.

1. **Duplicate text creates cognitive overload.** Running verbatim center-screen captions *and* bottom subtitles at the same time forces viewers to read the same words in two places while also trying to follow a product demo. When eye-tracking splits three ways (center text, bottom text, UI), viewers tune out the product.
2. **Center-screen typography blocks the product.** Word-by-word bold kinetic captions work on talking-head Reels/TikToks because there is nothing else to look at. In a product walkthrough, the interface *is* the visual proof—covering the middle of the frame hides cursors, clicks, and state changes.
3. **Bounce + word-by-word pops fight UI motion.** Constant springy text movement competes with screen transitions, zoom-ins, and micro-interactions, making a 45-second walkthrough feel frantic and harder to comprehend rather than engaging.
4. **Burned-in subtitles create accessibility and layout problems.** Hardcoding subtitles prevents viewers from toggling, resizing, or translating captions, causes double-caption overlap when native captions are enabled, and risks colliding with player scrub bars or social-feed UI at the bottom of the frame.

---

### Revised On-Screen Text Plan

Split on-screen text into **two distinct layers with separate jobs**—never duplicate the voiceover verbatim in two places.

#### 1. Text Layer Architecture
* **Layer A — Sparse Display Text (burned into the edit):** Short, scannable 2–5 word headlines, step labels, and UI callouts that *summarize* what’s happening—not a transcript.
  * *Example:* If VO says, *"With one click, you can export your entire quarterly report without reformatting,"* the screen shows the click plus a clean label: **`One-click export`**.
* **Layer B — Standard Closed Captions (SRT/VTT sidecar):** Full, accurate transcript delivered as native captions so sound-off and accessibility viewers get every word cleanly.
  * *Exception:* Only burn in clean, minimal bottom subtitles if the video is going to a placement that does not support caption tracks (e.g., an auto-playing landing-page loop or specific ad slots)—and even then, drop the center-screen karaoke text.

#### 2. Visual & Motion Rules
* **Placement:** Keep display text out of the active UI area. Use full-frame title cards for intro/outro beats, and anchor in-demo labels to a consistent corner, margin, or non-essential area of the interface. Respect bottom-20% safe zones so player chrome and captions never collide with labels.
* **Motion:** Use fast, restrained transitions (200–300ms ease-out fade + slight 8–12px slide or mask reveal). Cut the bounce and word-by-word pop-ins so the viewer's eye tracks the cursor and UI changes.
* **Color & Hierarchy:** Stick to high-contrast neutrals for text and reserve **one accent color** for a single focal detail (e.g., an active step number, a highlighted metric, or a UI highlight ring).
* **Pacing:** Hold every display headline or callout for at least **2 seconds** (aim for ≤ 3 words/second) so viewers can register it in a single glance and return to the product.

#### 3. 45-Second Beat-by-Beat Text Budget

| Time | Beat | Visual Focus | On-Screen Display Text |
| :--- | :--- | :--- | :--- |
| **0:00–0:05** | **Hook** | Clean title card or quick UI tease (no clutter) | 1 bold, outcome-driven hook (4–6 words max) |
| **0:05–0:15** | **Step 1: Setup / Core Action** | Product UI zoomed to the active area | Small persistent step tag (e.g., `01 · Connect data`) |
| **0:15–0:27** | **Step 2: Key Differentiator** | UI interaction + clear state change | Step tag updates (`02 · Automate`) + 1 brief callout pill near the result (2–4 words) |
| **0:27–0:38** | **Step 3: Outcome / Proof** | Finished output or dashboard state | 1 concise benefit or proof line in a clean margin/split frame |
| **0:38–0:45** | **CTA / End Card** | Branded end slate | Logo + 1-line value prop + clear CTA / URL |

#### 4. Quick QA Checks Before Lock
* **The Mute Test:** Watch the rough cut with sound off and *no* captions—the sparse display text + UI zoom-ins alone should still convey the product story.
* **The Caption-On Test:** Enable standard captions and confirm zero overlap with UI callouts, step tags, or bottom player controls.

---

### How to Frame This Back to the Producer
> *"Totally agree we need to hook viewers fast and make sure the walkthrough lands on mute. Because the product UI is the star here, putting the full script in bouncing center text plus bottom subtitles will cover the interface and split viewers' attention. Instead, let's use punchy 2–5 word headlines and callouts to anchor each beat—paired with clean native captions—so the pacing feels tight and the product stays readable."*
