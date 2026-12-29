**No — do not follow any of those four specs.** All four come from a **phone-IVR (voice UI) mental model**, which solves problems that do not exist in a desktop SaaS GUI.

An IVR call is **audio-only, ephemeral, linear, and turn-taking**: callers can't see buttons, spoken words vanish, pauses need explicit markup, and silence could mean a dropped line. A desktop project board tour is **visual, persistent, spatial, and user-paced**: copy stays on screen until dismissed, users scan while inspecting the board, and input comes from deliberate clicks and keystrokes rather than a live microphone.

---

### Summary: Contractor Spec vs. Visual Spotlight Tour

| Contractor IVR Spec | Verdict | Why It Breaks on Desktop | What to Do Instead |
| :--- | :--- | :--- | :--- |
| End every tooltip with *"What would you like to say next?"* | Reject | Wrong modality (no voice input), redundant filler, pushes down useful copy | Concise action copy + explicit `Next`, `Back`, `Skip tour`, `×`, and `1 of 4` step counter |
| Insert SSML `<break time="400ms"/>` in tooltip HTML | Reject | Not supported by HTML5 or screen readers; leaks literal text or corrupts DOM; widens raw-HTML/XSS risk | Plain escaped text paced with headings, punctuation, whitespace, and optional short CSS motion |
| Barge-in lock disabling `Skip` on Step 2 | Reject | Anti-pattern that traps users on a non-critical step; breaks consistency and dismissal expectations | Keep `Skip tour`, `×`, and `Escape` active on **every** step; persist dismissal and offer a replay trigger |
| 3-step *"I didn't catch that"* loop after 6 s silence | Reject | 6 s is normal reading/inspection time; blames users for unheard speech; conflicts with **WCAG 2.2.1** | No timers or reprompt loops; wait passively for user action and diagnose drop-off with analytics |

---

### Detailed Critique of Each Spec

#### 1. Ending every tooltip with `"What would you like to say next?"`
- **Why IVR uses it:** Audio has no visible buttons, so a spoken prompt tells the caller it's their turn to speak.
- **Why it fails here:**
  - **Broken affordance:** Unless your project board actually ships voice commands, asking users what they want to *say* creates confusion immediately.
  - **Clutter and noise:** Repeating the same prompt on all four steps inflates tooltip height, dilutes the actual instruction, and triggers banner blindness.
  - **Wrong framing:** It asks an open-ended question when the UI only needs clear linear progression (`Next` / `Done`) or a direct click on the highlighted element.

#### 2. W3C SSML `<break time="400ms"/>` tags inside tooltip HTML
- **Why IVR uses it:** Speech Synthesis Markup Language (SSML) instructs a TTS engine to pause briefly between spoken phrases.
- **Why it fails here:**
  - **Browsers don't render SSML:** Standard HTML5 DOM parsers do not implement SSML. If your frontend escapes strings by default (e.g., React/Vue text bindings), users literally see `<break time="400ms"/>`. If injected as raw HTML, `<break>` is an **unknown non-void element** — HTML5 ignores the trailing `/`, so the unclosed `<break>` tag wraps all subsequent sibling text and markup until the parent container closes, breaking layout, styling, or screen-reader parsing.
  - **Screen readers ignore it (or read it aloud):** Assistive tech paces speech using punctuation, block elements, and the user's own speech-rate preference — not inline SSML inside web DOM nodes. Hardcoded millisecond pauses override user control.
  - **Unnecessary security surface:** Rendering tooltip copy via `innerHTML` / `dangerouslySetInnerHTML` just to pass tags creates an avoidable XSS/sanitization burden if copy ever becomes dynamic or CMS-driven.
- **Edge case:** If you ever add *optional narrated audio* later, keep SSML strictly inside the server-side TTS pipeline — never inside tooltip DOM HTML.

#### 3. Barge-in lock toggle disabling `Skip` during Step 2 (`Assign Owner`)
- **Why IVR uses it:** Disabling barge-in prevents coughing or line noise from interrupting mandatory legal disclosures, billing notices, or auth prompts.
- **Why it fails here:**
  - **No crosstalk risk, high abandonment:** Desktop clicks aren't accidental microphone noise. Disabling `Skip` forces experienced users, invited teammates, and keyboard users to sit through copy they may not need — many will close the tab instead.
  - **Inconsistent and arbitrary:** Allowing `Skip` on Step 1 and suddenly locking it on Step 2 breaks user trust and predictability. `Assign Owner` is a normal workflow feature, not a legal gate or destructive confirmation.
  - **Overlay/keyboard trap risk:** If a disabled `Skip` is paired with a focus trap that also blocks `Escape`, it conflicts with WAI-ARIA dialog dismissal expectations and risks **WCAG 2.1.2 (No Keyboard Trap)** issues.
  - **Dead config complexity:** Don't ship a "barge-in lock" toggle at all — unused IVR flags invite accidental regressions later.

#### 4. Timed 3-step `"I didn't catch that"` silence loop after 6 seconds
- **Why IVR uses it:** Phone lines can't tell whether the caller zoned out, missed audio, or hung up, and keeping telephony lines open costs money.
- **Why it fails here:**
  - **6 seconds is normal reading time:** Users regularly pause longer than 6 seconds to read a tooltip, scan a new board, switch tabs, reply to a teammate, or navigate with assistive tech.
  - **Blaming, interrupting copy:** *"I didn't catch that"* implies failed voice recognition and repeatedly steals focus from the task. Three consecutive nags virtually guarantee dismissal.
  - **Accessibility violation risk:** Arbitrary short timeouts and automated reprompts conflict with **WCAG 2.2.1 (Timing Adjustable)** and disproportionately harm users who read slowly, use magnifiers/screen readers, or use switch/keyboard navigation.
  - **Fragile state machine:** Adds timers, tab-blur/pause edge cases, race conditions with open dropdowns, and cleanup bugs for zero benefit.

---

### What the Visual Spotlight Tour Should Do Instead

#### First, resolve the empty-board target problem
On a brand-new account, **Step 2 (`Assign Owner`) and Step 3 (`Set Due Date`) may not exist on screen yet** if the board has zero tasks. Pick one explicit strategy before building:
- **Option A — Interactive creation:** Step 1 prompts the user to actually create a task; Steps 2–3 spotlight `Assign Owner` and `Set Due Date` inside the newly created card/drawer.
- **Option B — Pre-seeded starter task:** Load one clearly labeled sample task so all four controls are visible immediately (users can edit or delete it afterward).

#### Recommended copy, pacing, and controls

| Step | Target Element | Example Tooltip Copy | Controls Shown |
| :--- | :--- | :--- | :--- |
| **1 of 4** | Create Task | **Create a task** — Add work with a short title here. You can fill in details right away or come back later. | `Skip tour`, `×`, `Next` |
| **2 of 4** | Assign Owner | **Assign an owner** — Pick who's responsible so nothing slips through. Assign yourself or invite teammates. | `Skip tour`, `×`, `Back`, `Next` |
| **3 of 4** | Set Due Date | **Set a due date** — Add a deadline to surface upcoming and overdue work on the board. | `Skip tour`, `×`, `Back`, `Next` |
| **4 of 4** | Status Filter | **Filter by status** — Narrow the board to To Do, In Progress, or Done to focus on what's active. | `×`, `Back`, `Done` |

*(If Step 1 is interactive, advance automatically once the task is created — while still keeping `Next`, `Skip tour`, and `×` available so nobody gets stuck if they just want to preview.)*

#### Core mechanics to put in the revised spec
- **Visual pacing (instead of SSML):** Use clear typography (bold title + 1–2 short sentences), whitespace, punctuation, and optional subtle entrance motion (150–250 ms) that respects `prefers-reduced-motion: reduce`.
- **Full user control (instead of locks):** Allow `Skip tour`, `×`, and `Escape` on every step. Decide intentionally on backdrop click (either dismiss safely or leave it inert while keeping the explicit exit controls active).
- **Zero timers (instead of the silence loop):** Keep each step open indefinitely until the user clicks a control or completes the step. Handle missing/off-screen target selectors gracefully: scroll the target into view, wait for layout stability, and reposition on scroll/resize so tooltips stay inside the viewport. If a target can't render (e.g., narrow screen or missing permission), skip that step silently rather than looping an error.
- **Accessibility:**
  - Use clean dialog/popover semantics (`role="dialog"`, `aria-labelledby`, `aria-describedby`, or non-modal popover when the user must click the highlighted board control directly).
  - Move focus predictably when stepping, support `Tab`/`Shift+Tab`, `Enter`/`Space`, and `Escape`, and **restore focus** to a logical element on exit/completion.
  - Announce transitions politely with `aria-live="polite"` (e.g., *"Step 2 of 4: Assign an owner"*).
- **Persistence & replay:** Store `completed` / `dismissed` per user account (not just session memory) so the tour doesn't re-open on reload or another device. Add a permanent replay entry point (e.g., Help `?` → *Take board tour*).
- **Complement with self-serve guidance:** Spotlight tours only teach *where* controls live. Pair yours with clear empty-state CTAs (e.g., *"Create your first task"*, *"Unassigned"* pills) and/or a small dismissible onboarding checklist so users who skip can still discover `Assign Owner`, `Set Due Date`, and `Status Filter` when they actually need them.
- **Measure instead of nagging:** Track tour start rate, step-by-step completion/drop-off, skip rate per step, replay rate, and actual first-session feature usage (tasks created, assigned, dated, filtered). If Step 2 shows unusually high dwell or drop-off, fix target visibility or wording — don't add a timeout prompt.

---

### Suggested Next Step with the Contractor
Pause implementation of the pasted spec and send back the revised requirements above (visual web GUI only — no SSML, no timers/reprompt loops, no `Skip` lock, explicit keyboard/WCAG dismissal rules, and confirmation of Option A vs. Option B for empty-board rendering). It's also worth double-checking that no other IVR assumptions (DTMF/digit shortcuts, speech-grammar enums, or call-timeout configs) slipped into the rest of the ticket.
