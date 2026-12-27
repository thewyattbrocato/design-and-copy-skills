This draft won't fit a 60-second developer CLI screencast and needs structural cuts before recording.

**Timing & word count (60-second target)**
- **Draft length:** 149 written words (148 split strictly on whitespace because of `errors—let`), expanding to **~172 spoken words** when `three-year`, `40,000`, `h-t-t-p-s`, and the CLI flags/path are pronounced aloud—**not counting** the 16 table lines it promises to read verbatim.
- **Target budget:** A 60-second developer CLI demo runs at **110–130 WPM** (**105–130 spoken words**), leaving **2–4 seconds of visual breathing room** around major screen transitions (such as after the command finishes).
- **Estimated overrun:** Without pauses or the 16 unscripted lines, ~172 spoken words already runs roughly **79–94 seconds** at 110–130 WPM. Reading 16 lines aloud would double or triple the clip.

### Everything to fix before recording

1. **Greeting, subscribe plug, and company backstory burn the opening.**
   - *Draft:* `"Hello everyone and welcome back to our channel! Before we dive in, remember to like and subscribe. Today I'm super excited to walk you through our company's three-year journey..."`
   - *Issue:* 41 written words (~43 spoken, **~20–23 seconds**, over a quarter of the draft) pass before the viewer sees a problem or payoff.
   - *Fix:* Cut the greeting, subscribe plea, `"super excited"`, and three-year history. Hook in the **first 5–10 seconds** by showing the problem or finished result (e.g., KestrelLint catching critical errors before merge).

2. **Unpronounceable strings and verbatim row reading.**
   - **Spelled-out URL:** `"h-t-t-p-s colon slash slash docs dot kestrellint dot dev slash getting hyphen started slash install"` (15 written tokens / 19 spoken). Show the short URL on screen or put it in the description—never read punctuation aloud.
   - **Dense CLI flags read aloud:** `` `kestrel-lint --config ./kestrel.yaml --format sarif --strict --no-color src/` `` expands from 8 written tokens to ~25 spoken words. Show exact syntax crisply on screen and narrate the intent instead (e.g., *"Run KestrelLint against `src` with strict SARIF output"*).
   - **16 table lines promised word for word:** Not only are those lines missing from the draft (making runtime unpredictable), reading 16 rows kills pacing. State the summary (`"14 warnings and 2 critical errors"`), then visually highlight the 1–2 critical lines and explain what they mean.

3. **Setup chores and redundant play-by-play narration.**
   - *Browser/curl install step:* Opening a browser to copy a `curl` command is a setup chore better placed in written docs (unless installing is the entire 60-second topic). Pre-install the CLI and pre-open the terminal and sample repo before hitting record.
   - *Redundant clicks:* `"click on the terminal window in the bottom left of your screen, type ..., and hit enter"` repeats what the viewer already watches happen. Let the visual track show the action; use voiceover to explain *why* you're running it and *what* changed.
   - *Written-prose clutter:* Long compound sentences (25–31 words) and filler like `"As you can see on the screen right here"` and `"word for word"` sound scripted and add nothing for audio-only or non-visual viewers. Use short active sentences and contractions.

4. **Unsourced numeric claims and missing truth checks.**
   - `"relied on by over 40,000 engineering teams"` — unverified adoption figure; supply a verified source or cut it.
   - `"That saves teams 12 hours every sprint!"` — unmeasured savings claim with no baseline, sample, or methodology; cut it or replace with a verified, attributed benchmark.
   - **Edited waits:** If installation or lint runtime is sped up or trimmed in post, label it on screen (e.g., `Output trimmed — real runtime: [measured time]`) rather than presenting it as real time.

5. **Wrong medium for part of the content.**
   - Copy-pasteable install commands, exact CLI flags, and full error tables work better in a **written quickstart / docs page** (linked beneath the video). Use the 60-second clip solely for the workflow payoff that benefits from motion plus narration.

6. **No payoff, trailing ellipses, and overloaded closing tease.**
   - The draft stops at `...` without showing the viewer what to *do* with those 2 critical errors or holding on a clean final state with one clear next step.
   - `"In our next section we'll cover CI caching, custom AST plugins, VS Code setup, and billing permissions..."` packs four unrelated topics (CI, extensibility, editor integration, and admin billing) into a 60-second close—and reads like an unedited excerpt from a much longer video.

7. **Missing two-column script format and readability plan.**
   - A single paragraph of prose hides timing, pauses, and visual-audio pairing. Rewrite as a **Time | Visual / On-Screen | Audio / Voiceover** table with explicit 2–4 second holds on transitions.
   - Putting the terminal `"in the bottom left of your screen"` makes CLI flags and error output unreadable on smaller viewports. Zoom/crop the terminal to fill the frame (or use a large, high-contrast font) and avoid locking voiceover to a screen corner.

8. **No accessibility plan.**
   - **Synchronized captions:** Specify captions covering all spoken lines (plus speaker labels if more than one voice speaks and any meaningful sound cues like an error chime). Do not burn permanent captions over the bottom edge if terminal output lives there.
   - **Integrated description:** Voicing `"14 warnings and 2 critical errors"` is the right instinct—keep that, drop `"on the screen right here"`, and briefly name what the critical finding is so non-visual viewers don't miss the payoff.
   - **Descriptive transcript:** Publish a text transcript with brief bracketed visual cues and the exact copy-pasteable command so viewers don't have to scrub video to copy flags.

---

**Before recording — confirm or cut**
- Placeholders to verify: `[verified team count or cut]`, `[measured sprint time saved + method, or cut]`, `[measured CLI runtime if edited/trimmed]`, exact naming consistency (`KestrelLint` product vs. `kestrel-lint` binary vs. `kestrellint.dev` domain), docs URL, exact flags/config path, and real output counts from the recorded sample repo.

**Cut / follow-up clip list**
- Install walkthrough & `curl` command → written quickstart doc (link in description)
- CI caching, custom AST plugins, VS Code setup, and billing permissions → separate follow-up clips or docs sections (and swap the ending to one clear next step)

Send over whichever claims and sample-repo details are confirmed if you want this rewritten into a timed 60-second `Time | Visual / On-Screen | Audio / Voiceover` script.
