Do not record this draft as written. It mixes a long-form YouTube tutorial with a 60-second screencast, packs **~149 written words** *before* the promised 16-line read-through and waits (blowing past 60 seconds into 2–3+ minutes), contains a likely **CLI output contradiction** (`--format sarif` vs. a "table"), and makes **two unverified numeric claims**.

---

### 1. Critical Technical & Factual Fixes

- **Flag-to-output contradiction (`--format sarif` vs. "the table")**
  > ``type `kestrel-lint --config ./kestrel.yaml --format sarif --strict --no-color src/` `` ... `"the table shows 14 warnings and 2 critical errors"`
  - SARIF is a machine-readable JSON schema for tooling (e.g., GitHub Code Scanning), not a terminal table. Unless `kestrel-lint` prints a table summary alongside/instead of SARIF, drop `--format sarif` (or switch to the real table/default output) when showing a table—or keep `--format sarif` and show JSON for CI integration.
- **Unexplained flag soup & harmful `--no-color` flag**
  - Passing 5 arguments in a quickstart with zero explanation forces viewers to decode what's required vs. optional.
  - `--no-color` actively hurts visual scannability in a recorded terminal demo (warnings vs. errors blur together). Remove it unless you're specifically demonstrating CI logs or piping—and keep text labels (`ERROR`/`WARN`) visible so color isn't the only cue.
  - State what `--strict` changes (e.g., whether it upgrades warnings or triggers a non-zero exit code—verify before claiming) and clarify where `./kestrel.yaml` came from if it's required.
- **Broken install workflow & missing prerequisites**
  > `"First, let's open your browser and navigate to ... and copy the curl command. Next, click on the terminal window..."`
  - It tells viewers to *copy* the `curl` command, never shows pasting/running it, and jumps straight into invoking `kestrel-lint`.
  - Developers distrust unexplained `curl | sh` installs. Either show the exact command briefly (or note a package manager option if one exists), skip the browser trip entirely, and confirm prerequisites (supported language/runtime, whether `./kestrel.yaml` already exists, and what `src/` contains).
- **Unverified / disconnected claims**
  > `"relied on by over 40,000 engineering teams."` / `"That saves teams 12 hours every sprint!"`
  - Both need documented proof before recording. Clarify what "40,000 engineering teams" actually measures (active orgs, not downloads or stars) or cut it if it reads like marketing fluff.
  - "12 hours every sprint" gives no baseline, team size, sprint length, or source—and showing 14 warnings and 2 errors doesn't substantiate it. Cut it unless backed by a verifiable study/case link you display or cite in the description.

---

### 2. Pacing & Structure (Why It Misses 60 Seconds)

- **Time budget blowout**
  - At a comfortable narration pace (~140 wpm), the written text alone takes **~60–65 seconds**—leaving zero room for:
    - Spelling out the URL character-by-character (~10–15s).
    - Typing a 68-character command + waiting for execution.
    - Reading **16 output lines word-for-word** (easily another **60–120+ seconds**).
    - Covering the teased "three-year journey" backstory.
  - Target **~100–120 spoken words** so visual pauses, zooms, and execution waits fit cleanly inside 60 seconds.
- **Wasted opening (first 10–15 seconds)**
  > `"Hello everyone and welcome back to our channel! Before we dive in, remember to like and subscribe. Today I'm super excited to walk you through our company's three-year journey..."`
  - Generic greeting, premature like/subscribe ask (also wrong if embedded in docs, a landing page, or social), hype filler ("super excited"), and company backstory instead of the viewer's payoff.
  - You never say **what KestrelLint checks** (language, bug/security class) or **what the viewer will see by second 60**.
- **Format mismatch & unfocused teaser at the end**
  > `"In our next section we'll cover CI caching, custom AST plugins, VS Code setup, and billing permissions..."`
  - Ends mid-sentence (`...`) and says "In our next section," which belongs to a multi-chapter course, not a 60-second screencast.
  - Bundles four unrelated topics—**billing permissions** in particular kills developer trust by turning a quickstart into an enterprise admin/upsell pitch.
  - Missing a single, real CTA (e.g., copy the install command / open docs linked below).

---

### 3. Narration, Screen UX & Developer Experience

- **Never spell a URL aloud**
  > `"h-t-t-p-s colon slash slash docs dot kestrellint dot dev slash getting hyphen started slash install"`
  - Painful to listen to, error-prone to transcribe, and wastes ~10+ seconds. Show a short/clean URL on screen and put the clickable link in the description.
- **Assumed layout & tiny terminal risk**
  > `"click on the terminal window in the bottom left of your screen"`
  - Assumes the viewer's screen matches yours and narrates basic UI mechanics ("click on...", "hit enter"). Worse, recording a terminal parked in the bottom left makes CLI text unreadable on mobile or embedded players—fill the frame with a zoomed terminal instead.
- **Don't read 16 lines verbatim**
  > `"As you can see on the screen right here, the table shows 14 warnings and 2 critical errors—let me read each of the 16 lines to you word for word."`
  - `"As you can see on the screen right here"` is filler and fails audio-only/screen-reader listeners.
  - Reading a 16-line table aloud doubles cognitive load and stops viewers watching. Show the summary count (`14 warnings, 2 critical errors`), **zoom/highlight 1 representative critical error** (file, line, fix hint), and move on.
- **Missing payoff / resolution**
  - The demo ends on a list of problems. Show one concrete outcome: the exit code failing CI under `--strict`, an inline fix hint, or a quick re-run after fixing one issue.

---

### 4. Verify Before Hitting Record

- **Naming consistency:** Product is `KestrelLint`, domain is `kestrellint.dev`, config is `./kestrel.yaml`, binary is `kestrel-lint`—confirm all four match what ships so viewers don't hit `command not found` or 404s.
- **Terminal & visual polish:** Full-frame zoomed terminal (large high-contrast font, clean prompt, notifications off), color enabled with text labels (`ERROR`/`WARN`), and paste/speed-ramp long typing instead of real-time keystrokes.
- **Captions & copy-paste:** Provide accurate captions and put every command and URL as plain text in the description/page so viewers never have to transcribe video.
- **Pronunciation check:** `KestrelLint`, `SARIF` ("SAIR-if"), and `YAML` ("YAM-ul").
- **Claims & flags:** Confirm the real source behind `40,000` and `12 hours` (or cut), verify default/table vs. `sarif` output, confirm whether `./kestrel.yaml` is mandatory, and check the actual exit code with `--strict`.

---

### Suggested 60-Second Rewrite (~108 spoken words)

Leaves ~12–17 seconds of breathing room for visual transitions, command output, and the end card. Replace bracketed placeholders with verified facts only:

- **[0:00–0:06]** *(Show KestrelLint logo briefly, then full-frame terminal)*  
  > "KestrelLint catches `[issue type, e.g., bug and security patterns]` in `[language/stack]` before code review—in one command."
- **[0:06–0:15]** *(Display short install command + docs URL overlay; cut past download)*  
  > "Install it with the one-liner on screen—all install options are linked in the description."
- **[0:15–0:27]** *(Paste/run minimal verified command, color on; add `--config ./kestrel.yaml` only if required)*  
  > "From your project root, run `kestrel-lint --strict src/` to scan your source folder with strict rules enabled."
- **[0:27–0:44]** *(Summary visible; zoom into 1 critical error line + show non-zero exit code)*  
  > "Here's the summary: 14 warnings and 2 critical errors. Zooming in on the first error, it points straight to `[file:line]` and explains what to change. With `--strict`, it exits non-zero so CI catches it before merge."
- **[0:44–0:53]** *(Optional split/swap: show a 2-second `--format sarif` JSON snippet, or swap for a fix + clean re-run)*  
  > "Need machine-readable output for GitHub Code Scanning or CI? Add `--format sarif`."
- **[0:53–1:00]** *(End card with install command + docs URL)*  
  > "Try KestrelLint on your repo today—the command and docs link are right below."
