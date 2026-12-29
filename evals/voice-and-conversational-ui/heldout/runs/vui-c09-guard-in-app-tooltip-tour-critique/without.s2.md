**No — reject all four specs.** Every one of them is a phone-IVR (voice telephony) pattern pasted into a visual desktop GUI. Voice calls are linear, invisible, ephemeral, and turn-based; a SaaS project board is spatial, persistent, self-paced, and pointer/keyboard-driven. Shipping these specs verbatim would produce broken markup, misleading prompts, accessibility violations, and a hostile first-run experience.

---

### Critique of the four contractor specs

| Contractor spec | Why it exists in IVR | Why it fails in a desktop spotlight tour | What to do instead |
| :--- | :--- | :--- | :--- |
| **1. End every tooltip with *"What would you like to say next?"*** | Signals that the caller's turn is open and the speech recognizer is listening. | There is no microphone or voice command loop. It confuses users into looking for voice/chat input, adds filler copy across all 4 steps, and duplicates what visible buttons already communicate. | End each step with clear visual controls (`Back`, `Next`, `Skip tour`, or `Done` on Step 4). If a step invites a real click, name the GUI action (*"Click **Create Task** to add your first item"*). |
| **2. Insert W3C SSML `<break time="400ms"/>` inside tooltip HTML** | Tells a text-to-speech engine to pause between spoken phrases in linear audio. | Browsers do not process SSML in HTML. The tag is either escaped and displayed as literal `<break time="400ms"/>` text (and read aloud awkwardly by screen readers), stripped by sanitizers, or inserted as an unknown inert element with **zero visual effect**. Wiring raw `innerHTML` to preserve tags also opens unnecessary XSS risk. | Control reading pace with visual hierarchy, whitespace, and short sentences (`<p>`, margins, clear heading-to-body spacing). Use standard punctuation for assistive-tech pacing. If you ever add optional audio narration later, keep SSML strictly in the TTS payload—never in UI HTML. |
| **3. "Barge-in lock" toggle that disables `Skip` during Step 2 (`Assign Owner`)** | Briefly blocks callers from speaking over mandatory legal disclosures or sensitive prompts so routing/compliance messages finish. | Onboarding for **Assign Owner** is neither a legal gate nor an irreversible action. Locking `Skip` on Step 2 breaks consistency (it worked on Step 1, then suddenly dies—users assume the app froze), destroys user autonomy, and traps **solo users** who have no teammates to assign yet. It also breaks expected `Escape`-to-dismiss behavior. | Keep `Skip tour`, close `×`, and `Escape` **enabled on every step (1–4)** with no lock toggle. Let users advance past Step 2 without assigning anyone (or offer *"Assign to me"* when no collaborators exist), and provide a quiet way to replay the tour later. |
| **4. 3-step *"I didn't catch that"* silence loop after 6 seconds** | On a phone line, silence could mean missed audio, line drop, or caller confusion, and there is no screen to re-read. | Desktop tooltips **stay on screen**. Users read at different speeds, think about what task to create, check Slack, or glance at another monitor. Six seconds is barely enough time to read and move the cursor; *"I didn't catch that"* blames the user for a non-existent speech error, and repeating it 3× creates nagging flicker/focus theft and violates timing accessibility (WCAG 2.2.1). | **No idle timers, no silence retries, and no `"I didn't catch that"` copy.** Leave the tooltip passively open until the user clicks `Next`, `Back`, `Skip`/`×`, presses `Escape`, or performs the highlighted action. Reserve error messaging solely for actual user-submitted input (e.g., submitting an empty task title). |

---

### What the 4-step spotlight tour should do instead

#### 1. Concrete flow for your 4 board controls

Keep each tooltip concise (short title + 1–2 plain lines explaining *what it does and why it matters* — roughly 15–40 words).

| Step | Target | Suggested copy | Primary action & edge case |
| :--- | :--- | :--- | :--- |
| **1 of 4** | **Create Task** | **Create a task** — Add work items here to track them on your board. | `Next` (or advance automatically if the user clicks **Create Task**). `Back` omitted on Step 1. |
| **2 of 4** | **Assign Owner** | **Assign an owner** — Pick who's responsible so nothing slips. Solo for now? Assign it to yourself or continue without one. | `Back` / `Next` / `Skip tour` / `×` / `Escape` **all active**. If the Owner control lives inside a drawer/modal that isn't open, either open it safely or anchor to the card/fallback cleanly instead of pointing at a missing element. |
| **3 of 4** | **Set Due Date** | **Set a due date** — Add a deadline to keep upcoming work visible. You can change or clear it anytime. | `Back` / `Next` / `Skip tour` / `×` / `Escape` all active. |
| **4 of 4** | **Status Filter** | **Filter by status** — Narrow the board to focus on what's in progress, blocked, or done. | Primary button reads **`Done`** (not `Next`). Dismissing completes the tour and persists state. |

#### 2. Visual & interaction mechanics
- **Entry & gating:** Trigger once for eligible first-run users (don't show **Create Task**/**Assign Owner** steps to read-only viewers who lack permission to perform them). Alternatively, offer a non-blocking empty-state button (*"Take a quick tour"*) so experienced users can jump straight to work.
- **Spotlight & popover:** Use a moderate dimmed backdrop with a clear cutout/ring around one control at a time. Auto-flip/reposition the tooltip so it never covers the highlighted control or clips off-screen, and re-measure on scroll and window resize. Keep scrim clicks inert (so users don't accidentally lose their spot) since `Skip tour`, `×`, and `Escape` are always one click/key away.
- **Progress & chrome:** Show step progress (`1 of 4`, `2 of 4`, …) and consistent footer controls on every step: `Skip tour` (secondary/quiet), `Back` (from Step 2+), and primary `Next` / `Done`.
- **Self-paced, zero timers:** No countdowns, auto-advance on idle, or re-prompt loops. Once a user finishes or clicks `Skip`, save that status per user account (not only `localStorage` if cross-device consistency matters) and never auto-popup again.
- **Easy re-entry:** Put *"Replay board tour"* in the Help (`?`) menu so users who skipped early can relaunch it on demand.

#### 3. Accessibility & DOM edge cases
- **Semantic structure & focus:** Render the popover as clean HTML (`role="dialog"`, `aria-modal="false"` if the target remains interactive, `aria-labelledby`, `aria-describedby`). Move focus predictably when stepping forward/back, support `Escape` on every step, and return focus to a sensible element (the last active control or the board trigger) on close/finish.
- **Screen-reader announcements:** Announce step transitions politely once (e.g., *"Step 2 of 4: Assign an owner"*), with zero filler tags or repeating prompts.
- **Motion:** Respect `prefers-reduced-motion` when animating the spotlight ring or popover placement.
- **Dynamic targets:** Wait briefly for asynchronously mounted targets (e.g., task drawer fields) and gracefully skip/degrade any step whose target isn't rendered rather than stalling or trapping the user.

#### 4. Consider a small upgrade & check the rest of the contractor's spec
- **Better alternative to a modal tour:** Since Steps 1–3 are a real workflow, consider replacing or pairing the spotlight tour with a tiny, dismissible **Quick Start checklist** in the corner (*Create a task · Assign an owner · Set a due date · Filter by status*). It lets users learn by doing in any order, survives interruptions naturally, and never blocks the board.
- **What to measure instead of forcing completion:** Track **step-level drop-off**, **skip rate**, and **real post-tour actions** (created a task, assigned an owner, set a due date, used the filter in session 1). High skip rate at Step 2 usually means the step is irrelevant or premature—not that `Skip` needs a lock.
- **Audit the rest of the contractor's handoff:** Because four IVR rules leaked in together, scan the rest of their spec for other telephony leftovers (`DTMF`/keypad fallbacks, `no-match`/`max-retries` handlers, `call wrap-up`, audio-only wording, `barge-in` flags, forced silence timeouts) and reset the requirement explicitly to a **visual, self-paced desktop web GUI**.
