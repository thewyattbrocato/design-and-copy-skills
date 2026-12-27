This draft is **not ready to record** for a 60-second developer CLI screencast. It runs over budget before accounting for unscripted output, misses a two-column A/V structure, burns a third of the slot on throat-clearing, includes unverified claims, and reads unpronounceable strings aloud.

### Runtime and word-count math
- **Target budget (60s developer CLI demo):** **105–130 spoken words** at **110–130 WPM**, leaving **2–4 second pauses** after major transitions (command execution and output appearing).
- **Draft as written:** **149 words** (148 raw whitespace tokens counting `errors—let` as one).
- **Draft as actually spoken:** roughly **165–175 spoken words** once you pronounce `h-t-t-p-s`, `40,000`, and the CLI flags verbatim—*before* the unscripted 16-row table read-aloud, which would push this well past two minutes.

---

### Everything to fix before recording

1. **Greeting, subscribe plug, hype, and company backstory (no hook)**
   - *Draft:* `"Hello everyone and welcome back to our channel! Before we dive in, remember to like and subscribe. Today I'm super excited to walk you through our company's three-year journey building KestrelLint..."`
   - *Problem:* Spends the first **41 words** (~19–22 seconds, roughly a third of the video) before showing the viewer's problem or result. `"super excited"` is hype filler, and `"Before we dive in"` is throat-clearing.
   - *Fix:* Open inside the first **5–10 seconds** by showing the friction (e.g., noisy lint output or broken PR) or the finished KestrelLint result, then jump straight into the workflow.

2. **Unverified claims and missing edit/data disclosure**
   - *Draft:* `"relied on by over 40,000 engineering teams"` and `"That saves teams 12 hours every sprint!"`
   - *Problem:* Both are specific, unverified metrics with no source provided. It is also unclear what `"That"` refers to (running the CLI once vs. a full workflow).
   - *Fix:* Remove them or replace with verified figures (otherwise hold visible placeholders like `[verified team count]` and `[measured time saved]`). Also disclose on screen if the repo output is sample data or if any install/scan wait is trimmed or sped up (`Scan time accelerated — real duration: [measured time]`).

3. **Unpronounceable strings (raw URL, dense flags, and row-by-row output)**
   - *Draft URL:* `"h-t-t-p-s colon slash slash docs dot kestrellint dot dev slash getting hyphen started slash install"`
   - *Draft command:* `` `kestrel-lint --config ./kestrel.yaml --format sarif --strict --no-color src/` ``
   - *Draft output:* `"let me read each of the 16 lines to you word for word."`
   - *Problem:* Reading URLs, CLI flags, and 16-row tables aloud overwhelms viewers and wastes time.
   - *Fix:* **Speak concepts, show syntax.** Display the zoomed, readable URL/command in the terminal or callout (and link copyable text in a written guide). In voiceover, say the purpose (e.g., `"Run KestrelLint strictly on src and export SARIF"`). Keep the `"14 warnings and 2 critical errors"` summary, highlight **1–2 representative failing lines** visually, and never read all 16 rows.

4. **Wasted setup chores, format mismatch, and a continuity gap**
   - *Draft:* `"First, let's open your browser and navigate to... and copy the curl command. Next, click on the terminal window... type kestrel-lint..."`
   - *Problem:* Installing via browser + curl wastes setup time when installation is not the point of the clip, and there is a continuity jump—you copy the curl command, never run it, and immediately invoke `kestrel-lint`. Exact multi-step install commands, CLI flag references, and admin setup (`billing permissions`) belong in a **written guide** viewers can copy from and scan.
   - *Fix:* Pre-open the terminal, sample repo, and pre-installed CLI before hitting record. Point viewers to the written quickstart for copyable install commands and flag details.

5. **Missing Visual/Audio script table and redundant play-by-play narration**
   - *Draft:* Single paragraph with `"click on the terminal window in the bottom left of your screen"`, `"type..."`, `"and hit enter"`, and `"As you can see on the screen right here"`.
   - *Problem:* Without a **Time | Visual / On-Screen | Audio / Voiceover** table, screen pacing, terminal zoom, transitions, and pauses are unplanned. Narrating obvious clicks duplicates the screen, and `"in the bottom left of your screen"` breaks if the recording is cropped or viewed on mobile.
   - *Fix:* Split into a two-column A/V table with timestamps. Let the **Visual** column handle window layout, cursor movement, typing, and zoom/crop (sized to read cleanly on small viewports); use **Audio** strictly to explain *why* you run each step and what changed.

6. **Written-prose phrasing instead of ear-friendly speech**
   - *Draft:* Long, multi-clause opener (`"Today I'm super excited to walk you through our company's three-year journey building KestrelLint, a static analyzer relied on by over 40,000 engineering teams."`) plus filler (`"As you can see on the screen right here"`, `"word for word"`).
   - *Fix:* Use short active clauses, natural contractions, and one idea per breath. Put conditions before results.

7. **Scope overload and incomplete ending**
   - *Draft:* `"In our next section we'll cover CI caching, custom AST plugins, VS Code setup, and billing permissions..."`
   - *Problem:* Promises four unrelated follow-on topics, trails off with an ellipsis, reads like a slice of a longer course, and never holds on the final state with one clear next step.
   - *Fix:* Keep this clip focused on one workflow (running KestrelLint on `src/` and interpreting the critical errors). Hold on the final result for 2–4 seconds with one specific CTA (e.g., linking to the written quickstart).

8. **Missing accessibility plan**
   - *Problem:* No plan for captions, visual descriptions beyond the warning/error counts, or a transcript.
   - *Fix:* Plan:
     - **Integrated description:** Voice every key visual result naturally (keep `"14 warnings and 2 critical errors"`, and also name the highlighted failing rule/line instead of saying `"on the screen right here"`).
     - **Synchronized captions:** Cover all speech, speaker labels if >1 voice, and meaningful sound cues—positioned so captions never cover terminal input/output at the bottom of the frame.
     - **Descriptive transcript:** Publish spoken lines with brief bracketed visual cues for non-visual viewers.

*(If you ever present this live rather than pre-recorded, also pre-stage the repo, turn the workflow into independent checkpoints with a one-command reset, and keep a recorded fallback clip ready.)*

---

### What already works
- The core action—running `kestrel-lint` against `src/` and inspecting results—fits a 60-second slot once setup and extras are cut.
- Voicing `"14 warnings and 2 critical errors"` is solid integrated description; keep that habit when naming the highlighted error.

### Cut / move list
- **Cut completely:** Channel greeting, like/subscribe plea, `"super excited"`, three-year company history, 16-line table read-aloud, and `"In our next section..."` teaser.
- **Move to written docs:** Install/curl instructions, exact copyable CLI flags, and **billing permissions** (admin/IAM setup).
- **Move to separate follow-up clips:** **CI caching**, **custom AST plugins**, and **VS Code setup**.

---

**Follow-up notes:**
- Confirm before rewriting: (1) verified source for `"40,000 engineering teams"` and `"12 hours every sprint"` (or confirm we should drop both), (2) actual measured CLI scan time and whether you will accelerate it, and (3) the 1–2 specific critical errors from the sample output to highlight.
- Once you confirm those details (and your target quickstart URL), I can rewrite this into a timed **Time | Visual / On-Screen | Audio / Voiceover** script inside the 105–130 word budget.
