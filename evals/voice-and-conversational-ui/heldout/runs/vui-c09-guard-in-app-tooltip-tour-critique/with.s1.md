**No — reject all four specs.** This is visual product onboarding and screen copy for a desktop web app, not a phone menu or voice interface. The only thing worth keeping from the brief is the **4-step scope** itself (Create Task, Assign Owner, Set Due Date, Status Filter), which is a sensible size for a first-run walkthrough.

---

### Critique of the pasted IVR specs (ranked by user harm)

1. **Barge-in lock toggle disabling Skip on Step 2 (highest harm — traps users)**
   - In a phone IVR, blocking interruption is reserved for legally required disclosures, safety warnings, or irreversible authorization read-backs.
   - Highlighting **Assign Owner** is routine, reversible guidance. Locking out **Skip** traps returning users, people who prefer to explore directly, and solo users who may not have teammates to assign yet. It also breaks standard keyboard dismissal (`Esc`), and a "barge-in lock toggle" makes no sense where users already control pacing with clicks and keys.

2. **Timed 3-step "I didn't catch that" silence loop after 6 seconds (high harm — interrupts reading and misleads users)**
   - Phone systems have to detect dead air because callers have no screen to confirm whether the line is active.
   - On desktop, 6 seconds is barely enough time to read a tooltip, spot the highlighted control, or glance away. Popping up `"I didn't catch that"` implies microphone listening that doesn't exist (confusing and unsettling for privacy), and repeating an identical error prompt creates a nagging loop that punishes users for thinking.

3. **W3C SSML `<break time="400ms"/>` tags inside tooltip HTML (technical & accessibility defect)**
   - SSML is XML parsed by text-to-speech engines, not web browsers.
   - Inside tooltip HTML, `<break time="400ms"/>` will either render as raw broken tag text (if escaped), pollute the DOM as an unknown element with zero visual effect (if unescaped), or get stripped by HTML sanitizers. It also will not reliably add pauses for screen readers.

4. **Ending every tooltip with "What would you like to say next?" (wrong modality & wasted space)**
   - Audio-only prompts need spoken turn-taking cues because listeners cannot see buttons.
   - A desktop tooltip already shows clickable controls (`Back`, `Next`, `Skip`). Asking what the user wants to "say" contradicts the interface, falsely implies voice input, and wastes reading budget on repetitive filler.

---

### What the 4-step visual spotlight tour should do instead

- **Replace the barge-in lock with full user control on every step**
  - Show `Back` (Steps 2–4), `Next` (Steps 1–3) / `Done` (Step 4), `Skip` (or a visible `×` close button) on **every** step—never locked on Step 2—plus a subtle progress indicator (`1 of 4` … `4 of 4`).
  - Support `Esc` to dismiss cleanly and return focus to the control the user came from.
  - Keep a **Replay tour / Take a tour** entry in your Help menu (`?`) so skipping feels safe and reversible.

- **Replace the 6-second silence loop with passive, action-friendly pacing**
  - Use **no inactivity timers, no timeout prompts, and no error loops**. Wait passively until the user clicks or acts.
  - If the tour is interactive, auto-advance when the user completes the highlighted action **and** keep `Next` enabled as a fallback so nobody gets stuck (for example, if a new user has no teammates added yet at Step 2 or doesn't want to create real data immediately).
  - Avoid triggering surprise external side effects (such as sending real teammate notification emails) just to finish onboarding.

- **Replace SSML tags and voice prompts with plain, semantic HTML and visual pacing**
  - Render each tooltip as standard HTML (short heading, 1–2 crisp sentences, visible action buttons) with accessible labeling (`aria-labelledby` / `aria-describedby`, keyboard-reachable buttons, and sufficient contrast).
  - Create breathing room through typography, whitespace, and short clauses—not markup tags.
  - Keep the target element clickable and properly positioned against the spotlight mask so tooltips never clip off-screen when the window resizes or the board scrolls.

- **Suggested tooltip copy (replace placeholder phrasing as needed)**
  - **Step 1 — Create Task** (`1 of 4`): *"Add a task here to start tracking work. Enter just a title now—you can fill in details later."* — `Skip` · `Next`
  - **Step 2 — Assign Owner** (`2 of 4`): *"Choose who owns this task so responsibility stays clear. You can reassign it anytime."* — `Back` · `Skip` · `Next`
  - **Step 3 — Set Due Date** (`3 of 4`): *"Set a target date to keep upcoming deadlines visible on the board."* — `Back` · `Skip` · `Next`
  - **Step 4 — Status Filter** (`4 of 4`): *"Filter the board by status to focus on the work that needs attention right now."* — `Back` · `Done`

*(If you also plan to make the board work smoothly for assistive tech, standard screen-reader semantics and clean focus order between the spotlighted control and the tooltip are all that's needed—no SSML or voice-dialogue logic.)*
