### What will go wrong in this meeting

1. **The draft actively invites taste debates.** Asking *"which layout looks cleanest and feels most modern"*, *"make the header pop more"*, and *"try a warmer look"* tells reviewers to judge visual polish on unstyled wireframes. A 30-minute call will burn out debating color warmth, energy, and header weight before anyone checks whether the onboarding flow works.
2. **There is no fidelity contract.** Without stating upfront that grayscale boxes, type, and spacing are placeholders, reviewers treat rough wireframes like half-finished mockups—and react to them feeling "cold," "plain," or "incomplete."
3. **The two stakeholders aren't scoped to the decisions they own.** With no targeted questions, a VP of Marketing naturally pulls toward brand tone and visual polish, while a Head of Operations' concerns (approval bottlenecks, missing docs, exception handling) either get squeezed out or arrive in minute 28 with no time to fix them.
4. **Structural gaps survive until visual design or build.** Time spent on headers hides the expensive bugs wireframes are meant to catch: asking for information too early, dead-end buttons, lost drafts when someone goes back, and missing non-happy states (empty queues, validation errors, failed uploads, pending Ops approvals, rejected/resubmit loops, role-gated views).
5. **No clear exit goal for 30 minutes.** "Take a look" gives reviewers no pre-read lens and leaves the meeting without a locked layout direction. (Also, if the options only tweak visual spacing rather than structure—or use lorem ipsum and happy-path-only screens—the meeting will drift even faster.)

---

### Rewritten Slack invite

```text
Hey both — sharing low-fidelity wireframes ahead of tomorrow's 30-minute review for the partner onboarding portal.

Fidelity note: these are intentionally unstyled greybox placeholders (layout, type, and spacing aren't final). Brand warmth, color, and header styling come in the next visual pass once we lock the structure.

Goal for tomorrow: pick one structural direction and catch any missing steps or edge cases before visual design starts.

If you have 5 minutes beforehand, please look at these four questions:
1. Step order (both): Are we asking partners for heavy details (docs, legal, billing) too early, or is the sequence right to get them to launch?
2. Ops handoff (Head of Ops): When a partner submits incomplete info or needs manual review, does the flow give Ops what's needed to approve, request changes, or reject—without kicking the partner back to Step 1?
3. Structure choice ([VP of Marketing / both]): Between Option A ([e.g., guided step-by-step wizard]) and Option B ([e.g., single checklist workspace]), which mental model fits how partners actually finish onboarding—ignoring how plain either looks right now?
4. Edge cases (both): What's missing when a partner logs in with nothing assigned yet, pauses mid-way and returns, needs to edit a submitted item, or hits an upload failure?

We'll park any visual/tone ideas for the visual design pass so we keep tomorrow focused on flow and structure.
```

*(Swap the bracketed option labels with the actual structural difference between your options—if you only have one layout, drop question 3 and keep the other three.)*

**Quick check before sending:** make sure the attached frames don't use lorem ipsum or repeated `"Item 1"` placeholders (use realistic partner names, long document titles, and statuses), and mark any unbuilt failure/pending states explicitly as `TBD` callouts so they're visibly on the table.

---

### How to steer the 30-minute review

#### Time-boxed agenda
- **0–3 min — Reset the contract & exit goal.** Re-state out loud that colors, warmth, and header polish are queued for the next pass, and name the one outcome: lock the flow structure and list missing steps/states.
- **3–12 min — Walk the flow, not aesthetics.** Trace entry → key decisions/branches → completion → backward/edit paths (noting whether drafts persist). Point directly at non-happy states: empty/first login, inline validation errors, upload/system failure retry, pending Ops hold, and who acts next.
- **12–22 min — Work the pre-sent questions.** Go one by one. Compare layout options on structural trade-offs (task order, visibility, friction), not neatness. Pull Head of Operations in specifically on approval/exception paths and VP of Marketing on partner-facing priority and sequencing.
- **22–27 min — Close gaps & confirm bounds.** Confirm max limits/rules to verify with engineering (file types/sizes, duplicate partners, roles/permissions) and mobile/narrow-screen stacking priority if relevant.
- **27–30 min — Lock decisions & park visual notes.** Read back the chosen structure, assign owners to open flow questions, and confirm parked brand/tone items move into the visual design brief.

#### Translating aesthetic comments live
Keep a visible **"Visual Pass Parking Lot"** note so the VP of Marketing feels heard without hijacking the clock, then convert the remark into a structural question:

| If someone says... | Log & redirect with... |
| --- | --- |
| *"Make the header pop more"* / *"Try a warmer look"* | Park for visual pass, then ask: **"Which item at the top needs to grab a partner's attention first, or is the primary action getting lost?"** |
| *"This feels cold / dated / plain"* | **"That's just the unstyled greybox—color and brand warmth come next. Ignoring the skin for a minute, is the order of info right for a brand-new partner?"** |
| *"Option A feels cleaner"* | **"What makes it easier to follow—fewer choices at once, clearer navigation, or less detail on each screen?"** |
| *"It feels cluttered / busy"* | **"Which two details on this screen aren't needed for the partner or Ops reviewer to make their next decision?"** |
| *"Just move [X] to Settings"* | **"What problem are we trying to solve for the user—is this step happening too often, or getting in the way of finishing onboarding?"** |

#### Leave the meeting with
- One chosen structure (with the reason why)
- List of confirmed non-happy states and edit/back paths to add before visual design
- Open operational/technical limits with an owner (`[confirm with Ops/backend]`)
- Separate parked list of tone/visual notes handed into the next pass
