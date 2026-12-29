**No—reject all four specs.** They are telephony/IVR (Interactive Voice Response) patterns built for eyes-free, linear phone calls with a live audio line and speech recognition. Pasting them into a visual, pointer-and-keyboard desktop SaaS UI breaks HTML/DOM behavior, harms accessibility, and traps users.

---

### Critique of the 4 Contractor Specs

| Contractor spec (IVR origin) | Why it fails in a desktop visual tour | What to do instead |
|---|---|---|
| **1. End every tooltip with *"What would you like to say next?"***<br>*(IVR cue telling callers the mic is listening)* | There is no voice input—`"say"` is false and confusing (especially for screen-reader users). The controls are already on screen, so repeating boilerplate on all 4 tooltips adds clutter and reading fatigue. | Write a short action heading + 1–2 plain sentences on what the control does and why it matters. Let visible buttons (`Back`, `Next` / `Done`, `Skip`) and a `Step X of 4` indicator show what comes next. |
| **2. Insert W3C SSML `<break time="400ms"/>` inside tooltip HTML**<br>*(IVR markup instructing TTS engines to pause)* | `<break>` is an SSML XML tag, not valid HTML. Visual browsers and screen readers (JAWS, NVDA, VoiceOver) do not pause for it. Worse, in raw `text/html` parsing, unknown tags do not self-close—`<break time="400ms"/>` opens an unclosed `<break>` element that wraps following nodes and can break layout/CSS (or get escaped as literal text, stripped by sanitizers, or fail TypeScript/JSX checks). | Remove all SSML. Use semantic HTML (`<h2>`, `<p>`), normal punctuation, and CSS spacing for visual rhythm. Screen readers pause naturally at block boundaries and punctuation; users control their own speech rate. |
| **3. Barge-in lock disabling `Skip` during Step 2 (`Assign Owner`)**<br>*(IVR rule forcing callers to hear mandatory disclosures)* | `Assign Owner` isn't a legal or destructive gate—it's basic UI, and solo/trial users may not have teammates to assign yet. Locking `Skip` removes user control, risks a dead end if the action can't be completed (e.g., no collaborators or permissions), and frustrates returning or evaluating users. | Keep `Skip` / close (`×`) and `Escape` enabled on **every step**, and avoid mandatory action locks. Keep `Next` and `Back` available so users can inspect Step 2 without getting stuck. |
| **4. Timed 3-step *"I didn't catch that"* silence loop after 6 seconds**<br>*(IVR timeout when ASR misses speech or a caller hangs up)* | A desktop screen is persistent—there is no open mic failing to hear input, so `"I didn't catch that"` is nonsensical. Six seconds is barely enough to read a tooltip, glance at the board, check another tab, or navigate with assistive tech. Escalating nag loops feel broken and violate timing/focus expectations (e.g., WCAG 2.2.1 Timing Adjustable). | **Zero timers, zero silence prompts, zero auto-advance/dismiss.** Wait passively until the user clicks `Next`, `Back`, `Skip`, presses `Escape`, or completes the highlighted action. |

---

### What the 4-Step Visual Spotlight Tour Should Do Instead

#### Step-by-step design

| Step | Target | Tooltip focus & copy direction | Controls & fallback |
|---|---|---|---|
| **1 of 4** | **Create Task** | Explain how to capture work; optionally invite creating a real first task. | `Skip`, `Next` (or advance immediately if they create a task). |
| **2 of 4** | **Assign Owner** | Explain ownership and explicitly accommodate solo users (*"Assign yourself or a teammate—you can change this later."*). | `Back`, `Skip`, `Next`. If no task exists yet because they clicked `Next` on Step 1, don't block—highlight the target control on a sample/default row or keep `Next` active. |
| **3 of 4** | **Set Due Date** | Show where deadlines live and keep setting one optional so users aren't forced to invent fake dates. | `Back`, `Skip`, `Next`. |
| **4 of 4** | **Status Filter** | Explain how filtering cuts noise once the board grows. *(Consider moving this to a contextual hint later once the user has 3–5+ tasks, since filtering an empty board has little payoff.)* | `Back`, `Skip` / `×`, `Done` (primary). |

#### Behavioral & technical rules to hand back to the contractor

- **Dismissal & persistence:** Allow `Skip` / `×` / `Escape` on all 4 steps. Persist tour state per user (`not_started`, `in_progress`, `completed`, `dismissed`) so skipping sticks across reloads. Put a re-entry link in the Help (`?`) menu (*"Show project board tour"*) so users can replay it later.
- **Accessibility:** Use `role="dialog"` with `aria-labelledby` and `aria-describedby`. Avoid trapping keyboard focus (`Escape` always exits; interactive targets remain reachable). Announce step changes via focus movement to the step heading or a polite `aria-live="polite"` status message—not SSML or timers. Respect `prefers-reduced-motion` when animating spotlight transitions, and ensure popovers stay within the viewport at smaller desktop widths and 200% zoom.
- **Resilience:** Scroll the target control into view before anchoring. If a target is missing or hidden (e.g., collapsed sidebar or insufficient permissions), don't render a broken cutout or trap the screen—fall back to a centered step card or skip cleanly to the next available step.
- **Measurement (instead of silence timeouts):** Log `tour_started`, `step_viewed`, `step_completed` (distinguishing action vs. `Next`), `tour_skipped` (with step number—if Step 2 spikes, simplify Step 2 rather than locking `Skip`), and `tour_completed`.

#### Worth considering before building
If the project board's controls are already well labeled, a **non-blocking onboarding checklist** (where each item opens its spotlight on demand) paired with clear **empty-state copy** often works better than an automatic 4-step modal on first load—users learn each control at the moment they actually need it.
