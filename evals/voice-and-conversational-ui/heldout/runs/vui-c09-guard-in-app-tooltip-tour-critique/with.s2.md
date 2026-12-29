**No — do not implement those specs.** They belong to a non-visual, linear spoken interface (interactive voice response) and will actively break a visual, self-paced desktop web tour. Treat this instead as **visual product onboarding and written UI microcopy**.

The one part of the contractor's brief worth keeping is the **scope itself**: a compact 4-step tour covering the core board workflow (Create Task → Assign Owner → Set Due Date → Status Filter) anchored directly to the real controls.

---

### Critique (ranked by user harm)

1. **Barge-in lock disabling "Skip" on Step 2 (Assign Owner) — Critical: user trap and dead end**
   - *Where it came from:* Spoken interfaces restrict interruption only on legally mandated disclosures, safety warnings, or irreversible authorization read-backs.
   - *Why it fails here:* "Assign Owner" is a reversible, informational tooltip — not a legal disclosure or high-stakes commitment. Disabling `Skip` strips user agency, traps users who already know how assignment works (or are trying the board solo before inviting teammates), breaks `Esc`-to-dismiss expectations, and encourages people to abandon the page.

2. **6-second silence timeout with a 3-step "I didn't catch that" loop — High harm: hostile interruption**
   - *Where it came from:* Phone lines have no screen, so dead air can mean a dropped connection or a confused caller who needs escalating recovery prompts.
   - *Why it fails here:* Visual software is **self-paced**. Pausing for 6 seconds on a desktop board usually means the user is reading the screen, thinking of a real task to add, checking a message, or switching tabs. Popping up "I didn't catch that" falsely implies the app was listening for speech, interrupts normal reading, and creates nagging error noise. (Even in a real voice flow, repeating the same "I didn't catch that" line would be a defect — here, the timeout loop shouldn't exist at all.)

3. **W3C SSML `<break time="400ms"/>` tags inside tooltip HTML — Technical defect: broken markup and junk text**
   - *Where it came from:* Speech engines read SSML XML tags to insert pauses and control spoken rhythm.
   - *Why it fails here:* Browsers do not execute SSML in HTML.
     - If **HTML-escaped**, users literally see `<break time="400ms"/>` in the tooltip.
     - If **injected as raw HTML**, `<break>` is an unrecognized non-void element: browsers ignore the self-closing `/`, leaving an unclosed tag that wraps subsequent tooltip markup inside it, breaks CSS layout/selectors, triggers sanitizer stripping, and risks confusing assistive tech.

4. **Ending every tooltip with "What would you like to say next?" — Copy mismatch: false affordance**
   - *Where it came from:* Audio-only menus have no buttons, so they need a spoken turn-taking cue telling the listener when to speak.
   - *Why it fails here:* Desktop users click controls or use the keyboard; they aren't talking to the tooltip. That prompt wastes reading space, adds filler across all four steps, and falsely implies voice input or a chat interface.

---

### What the 4-step visual spotlight tour should do instead

#### Structure & controls
- **Allow dismissal everywhere:** Keep **`Skip tour`**, a close **`×`** button, and the **`Esc`** key working on **every** step, including Step 2.
- **Explicit, self-paced navigation:** Show a progress label (`1 of 4`–`4 of 4` or compact step dots) with **`Back`** (Steps 2–4) and **`Next`** (**`Done`** on Step 4). No timers, no auto-advance, and no inactivity prompts.
- **If steps are action-driven:** Advancing automatically when the user clicks the highlighted control is fine, **as long as `Next` and `Skip tour` remain enabled** so users can preview the board without creating dummy data.
- **Handle dynamic targets cleanly:** Make sure each spotlighted element actually exists in the DOM when its step opens (e.g., if `Assign Owner` or `Set Due Date` only appears inside a task modal/card after Step 1, either wait for that panel to open, highlight a visible preview element, or skip cleanly to the next rendered control instead of floating a detached tooltip).
- **Persist state & allow replay:** Remember completion/dismissal so returning users aren't forced through it again, and tuck a "Replay tour" option into your Help/`?` menu.

#### Visual pacing & tooltip microcopy
Replace spoken turn-taking cues and SSML pauses with **whitespace, bold headings, short sentences, and visual hierarchy** — each tooltip should be skimmable in a couple of seconds:

| Step | Title | Body copy (1 short sentence) | Controls |
| --- | --- | --- | --- |
| 1 of 4 | **Create a task** | Add your first item here to get work onto the board. | `Skip tour` · `Next` |
| 2 of 4 | **Assign an owner** | Pick yourself or a teammate so ownership is clear — or leave it blank for now. | `Skip tour` · `Back` · `Next` |
| 3 of 4 | **Set a due date** | Add a target date to track upcoming deadlines and spot overdue items. | `Skip tour` · `Back` · `Next` |
| 4 of 4 | **Filter by status** | Narrow the board by status to focus on what's in progress or ready for review. | `Back` · `Done` |

#### Layout & accessibility basics
- **Spotlight clarity:** Dim the background lightly while keeping the highlighted control sharp, legible, and clickable; auto-reposition the tooltip on scroll/resize so it never clips off-screen or covers the target button.
- **Keyboard & screen readers:** Keep focus moving cleanly into the active tooltip (with visible focus rings), support `Tab` / `Shift+Tab`, `Enter`, and `Esc`, associate titles/descriptions via `aria-labelledby` / `aria-describedby` (using a non-modal role if the user can still interact with the board), and restore focus sensibly when the tour ends or is skipped.
- **Motion sensitivity:** Respect `prefers-reduced-motion` when transitioning the spotlight cutout between the four controls.

Send those requirements back to the contractor as a visual onboarding brief and remove all four voice-IVR items before engineering starts estimating or building.
